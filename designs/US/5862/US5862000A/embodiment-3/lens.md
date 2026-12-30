# Camera lens, 4 elements, 33.91 mm, f/2.89

- lens: US5862000A/embodiment-3
- source: US5862000A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.91
- f_number: 2.89
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 4
elements and one aspheric surface. The focal length is 33.91 mm at f/2.89, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.242 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.7292 | 2.9493 | 1.72916 / 54.68 | element 1 |
| 2 | 48.0953 | 0.92 | air |  |
| 3 | -40.5133 | 1 | 1.69895 / 30.12 | element 2 |
| 4 | 17.0242 | 2.4842 | air |  |
| 5 | 45.1214 | 2.25 | 1.79952 / 42.24 | element 3 |
| 6 | -28.1689 | 9.301 | air |  |
| 7 | -7.9116 | 1.3 | 1.52542 / 55.78 | element 4 |
| 8 | -10.6395 | 15.434067 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.5283E-05 | -1.0117E-06 | 1.6169E-08 | -1.4026E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.91 | mm | 0.136 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.4345 | mm | 0.0617 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- Stop: the text puts the aperture stop between the second and the third lens element. As a second
  possibility it names the space between the third and the fourth.
- **Corrected misprint:** the aspheric term A8 of surface 8 is 1.6169E-08, not -1.6169E-08; the sign
  is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of the
  field are now 25, 26, 24, 341 micrometers (rms radius); with the printed value they are 26, 235,
  619, 682. No other single wrong digit, sign or power of ten in the table does as well, and the
  printed focal lengths don't depend on this value.
