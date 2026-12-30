# Zoom lens, 16 elements, 27.483 to 77.5 mm, f/2.9

- lens: US5774267A/embodiment-3
- source: US5774267A
- example: Third Embodiment in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 27.483 to 77.5
- f_number: 2.9
- half_field_deg: 37.85 to 15.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements and 2 aspheric
surfaces. The focal length is 27.483 to 77.5 mm at f/2.9, with a half field of 37.85 to 15.3
degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d10 | d14 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | infinity | 2.9 | 37.85 | 53.142 | 7.063 | 1.532 | 16.889 | 39.683 |
| 2 | 43 | infinity | 2.9 | not given | 25.814 | 7.063 | 9.677 | 12.505 | 45.49 |
| 3 | 77.5 | infinity | 2.9 | 15.3 | 2.19 | 7.063 | 30.192 | 4.087 | 58.82 |
| 4 | 27.483 | 401.441 | not given | not given | 57.842 | 2.363 | 1.532 | 16.889 | 39.68165 |
| 5 | 40.409 | 419.214 | not given | not given | 30.684 | 2.179 | 9.677 | 12.505 | 45.48862 |
| 6 | 69.238 | 417.398 | not given | not given | 8.058 | 1.195 | 30.192 | 4.087 | 58.81693 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.747 | 2.3 | 1.603 / 65.42 | element 1 |
| 2 | 37 | 13 | air |  |
| 3 | -172.809 | 2.1 | 1.58913 / 61.09 | element 2 |
| 4 | 39.894 | 1 | air | asphere |
| 5 | 49.82 | 4.4 | 1.86074 / 23.01 | element 3 |
| 6 | 74.75 | d6 | air |  |
| 7 | 63.402 | 1.6 | 1.86074 / 23.01 | element 4 |
| 8 | 37.53 | 8.6 | 1.5168 / 64.1 | element 5 |
| 9 | -75.887 | 1.6 | 1.80458 / 25.5 | element 6 |
| 10 | -97.792 | d10 | air |  |
| 11 | 96.034 | 3.6 | 1.62041 / 60.14 | element 7 |
| 12 | 261.743 | 0.1 | air |  |
| 13 | 54.262 | 6 | 1.6968 / 55.6 | element 8 |
| 14 | -5995.277 | d14 | air |  |
| 15 | infinity | 2.8 | air | stop |
| 16 | -74.414 | 2.2 | 1.90265 / 35.72 | element 9 |
| 17 | -62.929 | 1.45 | 1.5168 / 64.1 | element 10 |
| 18 | 121.38 | 2.5 | air | asphere |
| 19 | -85.723 | 1.4 | 1.49782 / 82.52 | element 11 |
| 20 | 31.093 | 2.6 | 1.80458 / 25.5 | element 12 |
| 21 | 84.7589 | d21 | air |  |
| 22 | 459.69 | 1.4 | 1.86074 / 23.01 | element 13 |
| 23 | 40.24 | 7.3 | 1.49782 / 82.52 | element 14 |
| 24 | -49.771 | 0.1 | air |  |
| 25 | 62.369 | 7 | 1.67025 / 57.53 | element 15 |
| 26 | -76.454 | 5.2 | air |  |
| 27 | -32.524 | 2 | 1.80454 / 39.61 | element 16 |
| 28 | -50.194 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.0842 | -4.479E-07 | -5.6956E-10 | 7.9321E-13 | -2.6103E-16 |
| 18 | -4.946 | -3.2602E-06 | 1.121E-08 | -8.6879E-11 | 2.0447E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Third Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 39.683 | mm | 0.1734 | printed | Third Embodiment in text.md |
| f_2 | focal length | position 2 | 43 | mm | 0.172 | printed | Third Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.49 | mm | 0.258 | printed | Third Embodiment in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | Third Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.82 | mm | 0.465 | printed | Third Embodiment in text.md |
| magnification_4 | magnification | position 4 | -0.0631 |  | 0.0004 | printed | Third Embodiment in text.md |
| magnification_5 | magnification | position 5 | -0.0913 |  | 0.0005478 | printed | Third Embodiment in text.md |
| magnification_6 | magnification | position 6 | -0.1672 |  | 0.0010032 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 23 is printed as 49.771 here and as -49.771 in the twin patents US5847875A
  and US5835272A. Used: -49.771.
- The table marks surfaces 5 and 19 as aspheric and gives the terms for surfaces 4 and 19.
  US5835272A prints the same lens with the aspheric surfaces 4 and 17. The trace agrees: with the
  terms on surface 17 the axis is sharp.
- The stop is not in this table. US5835272A prints the same lens with the stop 2.8 mm in front of
  surface 15. It has a row of its own here (15); the patent numbers behind it are one lower.
- The table was read by an AI from the text of the patent and traced before it was taken.
