# Microscope objective, 2 elements, 15.73 mm

- lens: US4938573A/embodiment-7
- source: US4938573A
- example: Embodiment 7 in text.md
- type: microscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.73
- magnification: 0.1
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system". It has
2 elements and 2 aspheric surfaces. The focal length is 15.73 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign.

## System

- Object at a distance of 166.59 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.25 on the side of the specimen.
- Field: not given in the text.
- Image plane: the back of the cover glass. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.9712 | 4.6561 | 1.72916 / 54.68 | element 1, asphere |
| 2 | -4.96 | 4 | 1.80518 / 25.43 | element 2, asphere |
| 3 | -8.9272 | 19.6399 | air |  |
| 4 | infinity | 0.17 | 1.521 | cover glass |
| 5 | infinity | 0.000131858 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.6296E-04 | 1.6557E-05 | -1.9382E-06 | 4.229E-08 |
| 2 | 0 | 6.5503E-04 | -1.1932E-04 | 7.7928E-06 | -1.4453E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.73 | mm | 0.09438 | printed | Embodiment 7 in text.md |
| m | magnification |  | -0.1 |  | 0.0005 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the specimen distance as D = 19.6399. The specimen lies 0.17 mm behind the front
  of the cover glass, as the text says. With this the magnification is 10 and the distance from
  specimen to image 195.1 mm.
- The index of the cover glass is not printed. The usual 1.521 is taken.
- The image distance was calculated from the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
