# Microscope objective, 2 elements, 30.73 mm

- lens: US4938573A/embodiment-5
- source: US4938573A
- example: Embodiment 5 in text.md
- type: microscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.73
- magnification: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system". It has
2 elements and 2 aspheric surfaces. The focal length is 30.73 mm.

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

- Object at a distance of 146.29 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.1 on the side of the specimen.
- Field: not given in the text.
- Image plane: the back of the cover glass. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.1251 | 3.5 | 1.50137 / 56.4 | element 1, asphere |
| 2 | -4.6284 | 1.5 | 1.7552 / 27.51 | element 2 |
| 3 | -6.7881 | 43.6016 | air | asphere |
| 4 | infinity | 0.17 | 1.521 | cover glass |
| 5 | infinity | 0.001020819 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.456E-04 | -2.4686E-05 | 1.5189E-06 | -6.6566E-08 |
| 3 | 0 | -3.2559E-05 | -3.8673E-06 | 1.8117E-07 | -5.2036E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.73 | mm | 0.18438 | printed | Embodiment 5 in text.md |
| m | magnification |  | -0.25 |  | 0.00125 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the specimen distance as D = 43.6016. The specimen lies 0.17 mm behind the front
  of the cover glass, as the text says. With this the magnification is 4 and the distance from
  specimen to image 195.1 mm.
- The index of the cover glass is not printed. The usual 1.521 is taken.
- The image distance was calculated from the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
