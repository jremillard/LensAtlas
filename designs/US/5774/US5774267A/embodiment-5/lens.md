# Zoom lens, 16 elements, 27.656 to 82.5 mm, f/2.9

- lens: US5774267A/embodiment-5
- source: US5774267A
- example: Fifth Embodiment in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 27.656 to 82.5
- f_number: 2.9
- half_field_deg: 38.05 to 14.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements and 2 aspheric
surfaces. The focal length is 27.656 to 82.5 mm at f/2.9, with a half field of 38.05 to 14.45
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
| 1 | 28.9 | infinity | 2.9 | 38.05 | 54.125 | 10.017 | 3.609 | 17.467 | 38.579 |
| 2 | 50 | infinity | 2.9 | not given | 18.73 | 10.017 | 15.792 | 10.521 | 47.951 |
| 3 | 82.5 | infinity | 2.9 | 14.45 | 1.278 | 10.017 | 37.934 | 2.699 | 57.261 |
| 4 | 27.656 | 395.278 | not given | not given | 59.102 | 5.039 | 3.609 | 17.467 | 38.57874 |
| 5 | 46.769 | 416.064 | not given | not given | 24.513 | 4.235 | 15.792 | 10.521 | 47.94842 |
| 6 | 73.244 | 409.886 | not given | not given | 8.259 | 3.036 | 37.934 | 2.699 | 57.25557 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.649 | 2.3 | 1.603 / 65.42 | element 1 |
| 2 | 42.005 | 12 | air |  |
| 3 | -200.063 | 2 | 1.6516 / 58.5 | element 2 |
| 4 | 39.669 | 1.7 | air | asphere |
| 5 | 56.552 | 4.4 | 1.86074 / 23.01 | element 3 |
| 6 | 80.192 | d6 | air |  |
| 7 | 74.866 | 1.6 | 1.86074 / 23.01 | element 4 |
| 8 | 42.253 | 8.6 | 1.5168 / 64.1 | element 5 |
| 9 | -111.649 | 1.6 | 1.80458 / 25.5 | element 6 |
| 10 | -125.706 | d10 | air |  |
| 11 | 63.859 | 6 | 1.62041 / 60.14 | element 7 |
| 12 | -143.764 | 0.1 | air |  |
| 13 | 48.361 | 4 | 1.6968 / 55.6 | element 8 |
| 14 | 63.052 | d14 | air |  |
| 15 | infinity | 2.8 | air | stop |
| 16 | -80.845 | 2.2 | 1.90265 / 35.72 | element 9 |
| 17 | 140.24 | 1.4 | 1.5168 / 64.1 | element 10 |
| 18 | 83.911 | 2.5 | air | asphere |
| 19 | -73.986 | 1.4 | 1.49782 / 82.52 | element 11 |
| 20 | 31.399 | 3.5 | 1.80458 / 25.5 | element 12 |
| 21 | -1240.249 | d21 | air |  |
| 22 | 138.989 | 1.4 | 1.86074 / 23.01 | element 13 |
| 23 | 33.034 | 7.3 | 1.49782 / 82.52 | element 14 |
| 24 | -42.064 | 0.1 | air |  |
| 25 | 55.077 | 7 | 1.67025 / 57.53 | element 15 |
| 26 | -116.05 | 5.2 | air |  |
| 27 | -48.854 | 2 | 1.80454 / 39.61 | element 16 |
| 28 | -180.965 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.927 | -4.479E-07 | -5.8276E-10 | 6.0545E-13 | -2.6103E-16 |
| 18 | 10.1165 | -3.2602E-06 | 2.0017E-08 | -8.6879E-11 | 2.0447E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Fifth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.579 | mm | 0.1734 | printed | Fifth Embodiment in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Fifth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.951 | mm | 0.3 | printed | Fifth Embodiment in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Fifth Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.261 | mm | 0.495 | printed | Fifth Embodiment in text.md |
| magnification_4 | magnification | position 4 | -0.0642 |  | 0.0004 | printed | Fifth Embodiment in text.md |
| magnification_5 | magnification | position 5 | -0.1074 |  | 0.0006444 | printed | Fifth Embodiment in text.md |
| magnification_6 | magnification | position 6 | -0.1813 |  | 0.0010878 | printed | Fifth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Four numbers of this table are printed differently in the twin patents US5847875A and US5835272A,
  and only theirs give the printed focal lengths and image distances: radius 1 is 68.649 (printed
  64.649), and the thicknesses behind surfaces 4, 11 and 19 are 1.70, 6.00 and 3.50 (printed 1.00,
  3.60 and 2.60).
- The second asphere is printed for surface 18. US5835272A has it on surface 17, and the trace
  agrees.
- The stop is not in this table. US5835272A prints the same lens with the stop 2.8 mm in front of
  surface 15. It has a row of its own here (15); the patent numbers behind it are one lower.
- The table was read by an AI from the text of the patent and traced before it was taken.
