# Zoom lens, 10 elements, 1 to 2.82532 mm, f/3.6 to 5.65

- lens: US5793536A/embodiment-2
- source: US5793536A
- example: Embodiment 2 (table 2) in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.82532
- f_number: 3.6 to 5.65
- half_field_deg: 41 to 16.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 1 to 2.82532 mm at f/3.6 to 5.65, with a half field of 41 to 16.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d18 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.6 | 41 | 1.57736 | 0 | 1.57698 |
| 2 | 1.69907 | not given | not given | 0.64659 | 0.24272 | 1.98962 |
| 3 | 2.82532 | 5.65 | 16.3 | 0.11582 | 0.48545 | 2.80274 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6812 | 0.0825 | 1.840421 / 43.35 | element 1 |
| 2 | 0.7476 | 0.0015 | 1.50803 / 56.14 | element 2 |
| 3 | 0.6291 | 0.4223 | air | asphere |
| 4 | -7.9732 | 0.0777 | 1.6935 / 53.75 | element 3 |
| 5 | 2.8752 | 0.0049 | air |  |
| 6 | 1.4401 | 0.1942 | 1.79504 / 28.56 | element 4 |
| 7 | 24.2724 | d7 | air |  |
| 8 | infinity | 0.0243 | air | stop |
| 9 | 1.1005 | 0.1505 | 1.603001 / 65.42 | element 5 |
| 10 | 15.5934 | 0.0049 | air |  |
| 11 | 1.1748 | 0.1311 | 1.603001 / 65.42 | element 6 |
| 12 | 3.5567 | 0.0049 | air |  |
| 13 | 0.82 | 0.2185 | 1.5168 / 64.1 | element 7 |
| 14 | -2.0555 | 0.1117 | 1.834 / 37.17 | element 8 |
| 15 | 0.6163 | 0.0728 | air |  |
| 16 | 1.9344 | 0.0485 | 1.772789 / 49.45 | element 9 |
| 17 | 0.6819 | 0.2476 | 1.51823 / 58.9 | element 10 |
| 18 | -1.4145 | d18 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.85 | 1.4522E-01 | 3.0159E-01 | -5.3659E-01 | 3.5744E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 2 (table 2) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.57698 | mm | 0.004 | printed | Embodiment 2 (table 2) in text.md |
| f_2 | focal length | position 2 | 1.69907 | mm | 0.0068 | printed | Embodiment 2 (table 2) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.98962 | mm | 0.004 | printed | Embodiment 2 (table 2) in text.md |
| f_3 | focal length | position 3 | 2.82532 | mm | 0.0113 | printed | Embodiment 2 (table 2) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.80274 | mm | 0.004 | printed | Embodiment 2 (table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K. The table below has K.
- The patent prints 0.60000 for the space behind surface 18 at the wide end. It is 0, as in
  embodiment 1: only then the image distance is 1.577 as printed, at the other two positions it
  agrees too. With 0.6 the image would lie 0.6 off.
- Surface 19 is a stopper against flare that moves by itself.
- All lengths are given for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
