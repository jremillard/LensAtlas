# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-2
- source: US4767201A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.387 | 9.33 | 1.6228 / 57 | element 1 |
| 2 | 44.798 | 3.33 | air | asphere |
| 3 | -118.415 | 2.67 | 1.84666 / 23.9 | element 2 |
| 4 | 45.426 | 3 | air |  |
| 5 | 55.596 | 5.67 | 1.5927 / 35.3 | element 3 |
| 6 | -53.948 | 22.75 | air |  |
| 7 | -14.933 | 3.33 | 1.6968 / 55.5 | element 4 |
| 8 | -18.723 | 42.62 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.57204E-03 | 1.98838E-06 | -6.33022E-08 | 5.57988E-10 | 3.93575E-11 | 9.57151E-13 | 1.75406E-14 | 2.80037E-16 |
| 8 | 0 | 2.39772E-03 | -6.27124E-06 | 8.70726E-07 | -2.75923E-08 | -2.01539E-10 | 2.29204E-12 | 7.1409E-13 | 1.13852E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 42.62 | mm | 0.6 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 6 is printed as -59.948. Read as -53.948 the focal length is 100.03 and the
  image distance 42.64 (printed: 100 and 42.62), and the front group has its printed focal length
  66.48; as printed the focal length is 110.7.
- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
