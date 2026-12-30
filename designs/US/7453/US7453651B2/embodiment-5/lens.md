# Zoom lens, 7 elements, 6.26 to 17.84 mm, f/2.88 to 5.49

- lens: US7453651B2/embodiment-5
- source: US7453651B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.26 to 17.84
- f_number: 2.88 to 5.49
- half_field_deg: 37.41 to 14.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 5 aspheric surfaces. The focal length is 6.26 to 17.84 mm at f/2.88 to 5.49, with
a half field of 37.41 to 14.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.26 | 2.88 | 37.41 | 15.27 | 3.64 | 0.49 | 0.504163 |
| 2 | 10.57 | 3.87 | 23.365 | 7.35 | 2.34 | 4.87 | 0.520077 |
| 3 | 17.84 | 5.49 | 14.15 | 2.34 | 1.29 | 11.55 | 0.515919 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.53 | 0.72 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 6.014 | 2.52 | air | asphere |
| 3 | 8.465 | 1.65 | 1.84666 / 23.78 | element 2 |
| 4 | 12.74 | d4 | air |  |
| 5 | 8.642 | 1.2 | 1.497 / 81.61 | element 3 |
| 6 | 108.053 | 0.1 | air |  |
| 7 | 4.408 | 1.94 | 1.497 / 81.61 | element 4, asphere |
| 8 | 31.203 | 0.81 | air | asphere |
| 9 | 5.627 | 0.4 | 2.1312 / 24.07 | element 5 |
| 10 | 3.302 | 2.7 | air |  |
| 11 | 54.71 | 1.36 | 1.5927 / 35.45 | element 6 |
| 12 | -7.874 | d12 | air |  |
| 13 | -7.408 | 0.8 | 1.5247 / 56.24 | element 7, asphere |
| 14 | -32.229 | d14 | air |  |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.0355E-04 | -4.28609E-05 | 1.76131E-06 | -3.57512E-08 | 3.82707E-10 | -2.3254E-12 | 9.28144E-15 |
| 2 | 0 | 1.71896E-04 | -4.49118E-05 | 2.78647E-07 | 3.78293E-08 | -5.34599E-10 | -2.23641E-11 | 2.16889E-13 |
| 7 | 0 | -6.92098E-04 | -1.58003E-05 | -7.7101E-06 | 0 | 0 | 0 | 0 |
| 8 | 0 | 3.40368E-04 | -4.3629E-05 | -6.64013E-06 | 0 | 0 | 0 | 0 |
| 13 | 0 | 4.72582E-04 | 3.48734E-05 | 1.296E-06 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.26 | mm | 0.025 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 10.57 | mm | 0.0423 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 17.84 | mm | 0.0714 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
