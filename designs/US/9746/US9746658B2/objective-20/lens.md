# Microscope objective, 26 elements, 9 mm, NA 1.45

- lens: US9746658B2/objective-20
- source: US9746658B2
- example: Objective 20
- type: microscope objective
- elements: 26
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 1.45
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for microscope". It has 26
elements and 7 aspheric surfaces. The focal length is 9 mm, the numerical aperture on the side of
the specimen 1.45. The printed magnification is 20. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 26.1.
- Field: image heights up to 0.75.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.0961 | 4.428 | 1.88306 / 40.76 | element 1, patent surface 44 |
| 2 | -112.0266 | 0.179 | air | asphere, patent surface 43 |
| 3 | 42.7157 | 3.952 | 1.63779 / 42.41 | element 2, patent surface 42 |
| 4 | 94.2453 | 0.762 | air | patent surface 41 |
| 5 | 24.7079 | 3.515 | 1.73806 / 32.26 | element 3, patent surface 40 |
| 6 | 34.5889 | 0.8 | 1.88306 / 40.76 | element 4, patent surface 39 |
| 7 | 20.6189 | 6.143 | air | patent surface 38 |
| 8 | 52.3966 | 0.8 | 1.75504 / 52.32 | element 5, patent surface 37 |
| 9 | 20.0794 | 6.746 | air | asphere, patent surface 36 |
| 10 | -29.8465 | 0.8 | 1.61803 / 63.33 | element 6, asphere, patent surface 35 |
| 11 | 497.5063 | 32.508 | air | asphere, patent surface 34 |
| 12 | 61.1012 | 2.764 | 1.73806 / 32.26 | element 7, patent surface 33 |
| 13 | 150.7254 | 0.8 | 1.49702 / 81.54 | element 8, patent surface 32 |
| 14 | 35.478 | 12.898 | air | patent surface 31 |
| 15 | -17.8456 | 3.874 | 1.73806 / 32.26 | element 9, patent surface 30 |
| 16 | -51.6704 | 8.297 | 1.49702 / 81.54 | element 10, patent surface 29 |
| 17 | -37.1811 | 0.1 | air | patent surface 28 |
| 18 | -114.8265 | 24.782 | 1.43876 / 94.93 | element 11, patent surface 27 |
| 19 | -26.0501 | 2.177 | 1.63779 / 42.41 | element 12, patent surface 26 |
| 20 | -32.517 | 0.1 | air | patent surface 25 |
| 21 | -141.2766 | 15.109 | 1.43876 / 94.93 | element 13, patent surface 24 |
| 22 | -38.1549 | 0.8 | 1.75504 / 52.32 | element 14, patent surface 23 |
| 23 | -83.7721 | 0.1 | air | patent surface 22 |
| 24 | 107.8277 | 32.698 | 1.43876 / 94.93 | element 15, patent surface 21 |
| 25 | -44.4911 | 0.8 | 1.75504 / 52.32 | element 16, patent surface 20 |
| 26 | -185.5705 | 4.869 | 1.84676 / 23.78 | element 17, patent surface 19 |
| 27 | -112.6466 | 0.1 | air | patent surface 18 |
| 28 | 99.6579 | 12.359 | 1.43876 / 94.93 | element 18, asphere, patent surface 17 |
| 29 | infinity | 2.027 | air | patent surface 16 |
| 30 | 399.1036 | 22.136 | 1.43876 / 94.93 | element 19, patent surface 15 |
| 31 | -77.5618 | 2.488 | 1.63779 / 42.41 | element 20, patent surface 14 |
| 32 | 131.1968 | 29.394 | 1.43876 / 94.93 | element 21, patent surface 13 |
| 33 | -84.4233 | 0.1 | air | patent surface 12 |
| 34 | 902.432 | 8.203 | 1.5691 / 71.3 | element 22, asphere, patent surface 11 |
| 35 | -206.0617 | 0.1 | air | asphere, patent surface 10 |
| 36 | 90.602 | 9.249 | 1.5691 / 71.3 | element 23, patent surface 9 |
| 37 | 211.5322 | 0.127 | air | patent surface 8 |
| 38 | 29.8689 | 24.266 | 1.5691 / 71.3 | element 24, patent surface 7 |
| 39 | 34.1464 | 2.533 | air | patent surface 6 |
| 40 | 14.9779 | 13.099 | 1.88306 / 40.76 | element 25, patent surface 5 |
| 41 | 7.9038 | 2.192 | 1.51635 / 64.14 | element 26, patent surface 4 |
| 42 | infinity | 0.655 | 1.51486 / 41 | patent surface 3 |
| 43 | infinity | 0.17 | 1.52347 / 54.41 | patent surface 2 |
| 44 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -18.5319 | 1.484E-07 | 0 | 0 | 0 |
| 9 | -0.0104 | 1.169E-06 | 1.636E-08 | 9.606E-11 | 0 |
| 10 | -3.285 | 1.357E-05 | -9.443E-08 | 2.053E-10 | 0 |
| 11 | -92.9382 | 9.24E-06 | -1.262E-07 | 2.565E-10 | 0 |
| 28 | -0.434 | -2.27E-07 | -1.494E-11 | 4.829E-15 | 0 |
| 34 | -92.9161 | -2.085E-08 | 3.402E-11 | 1.112E-14 | 0 |
| 35 | -0.7052 | -1.849E-08 | 1.547E-11 | 1.063E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 30 and a magnification of 20.
