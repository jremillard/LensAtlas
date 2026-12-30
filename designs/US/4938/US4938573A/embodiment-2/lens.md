# Microscope objective, 2 elements, 29.54 mm

- lens: US4938573A/embodiment-2
- source: US4938573A
- example: Embodiment 2 in text.md
- type: microscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 29.54
- magnification: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system". It has
2 elements and 2 aspheric surfaces. The focal length is 29.54 mm.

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

- Object at a distance of 158.42 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.1 on the side of the specimen.
- Field: not given in the text.
- Image plane: the back of the cover glass. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.2964 | 6.5 | 1.60311 / 60.7 | element 1 |
| 2 | -63.3212 | 7 | 1.72825 / 28.46 | element 2, asphere |
| 3 | 16.6703 | 22.9673 | air | asphere |
| 4 | infinity | 0.17 | 1.521 | cover glass |
| 5 | infinity | 0.0004486799 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.0957E-04 | -4.3432E-06 | 8.6022E-08 | -1.648E-10 |
| 3 | 0 | 3.2341E-04 | 3.3521E-06 | -2.4172E-08 | 6.8773E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.54 | mm | 0.17724 | printed | Embodiment 2 in text.md |
| m | magnification |  | -0.25 |  | 0.00125 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the specimen distance as D = 22.9673. The specimen lies 0.17 mm behind the front
  of the cover glass, as the text says. With this the magnification is 4 and the distance from
  specimen to image 195.1 mm.
- The index of the cover glass is not printed. The usual 1.521 is taken.
- The image distance was calculated from the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
