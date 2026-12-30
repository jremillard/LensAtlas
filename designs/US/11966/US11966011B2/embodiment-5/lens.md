# Wide-angle lens, 6 elements, 1.7 mm, f/1.94

- lens: US11966011B2/embodiment-5
- source: US11966011B2
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.7
- f_number: 1.94
- half_field_deg: 60.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 1.7 mm at f/1.94, with a
half field of 60.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.5301 | 0.2862 | 1.55 / 56.1 | element 1, asphere |
| 2 | 1.638 | 0.7849 | air | asphere |
| 3 | 1.592 | 0.3209 | 1.62 / 25.9 | element 2, asphere |
| 4 | 2.2215 | 0.4931 | air | asphere |
| 5 | infinity | 0.058 | air | stop in the patent, stop |
| 6 | 3.9826 | 0.6253 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -1.6795 | 0.3671 | air | 6 in the patent, asphere |
| 8 | -3.4217 | 0.235 | 1.68 / 19.2 | 7 in the patent, element 4, asphere |
| 9 | 8.6031 | 0.0698 | air | 8 in the patent, asphere |
| 10 | 6.9368 | 0.8699 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.0088 | 0.3551 | air | 10 in the patent, asphere |
| 12 | 0.853 | 0.3723 | 1.64 / 24 | 11 in the patent, element 6, asphere |
| 13 | 0.7265 | 0.4135 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.5789 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0.12738 | -0.09985 | 0.057686 | -0.02316 | 0.006361 | -0.00113 | 1.17E-04 |
| 2 | -0.3795 | 0.12178 | -0.08387 | -0.01063 | 0.034734 | -0.01599 | 0.002281 | 0 |
| 3 | 0.2138 | -0.01062 | 0.05378 | -0.12373 | 0.21404 | -0.11629 | 0 | 0 |
| 4 | 6.6372 | 0.061092 | 0.027128 | 0.12973 | -0.08031 | 0.18707 | 0 | 0 |
| 6 | 9.3748 | -0.01478 | -0.0217 | -0.00125 | -0.07103 | 0 | 0 | 0 |
| 7 | 1.6145 | -0.03451 | 0.005506 | 0.079167 | -0.40056 | 0.50998 | 0.41476 | -1.3778 |
| 8 | 5.1264 | -0.11862 | -0.37257 | 2.1056 | -5.6047 | 8.6436 | -8.0673 | 4.2118 |
| 9 | 0 | -0.04291 | -0.57628 | 1.9112 | -3.2057 | 3.27 | -2.0232 | 0.69719 |
| 10 | -71.1483 | 0.061764 | -0.5362 | 1.1296 | -1.4308 | 1.1828 | -0.60509 | 0.1724 |
| 11 | 0.309 | -0.3171 | 0.79555 | -1.3322 | 1.4883 | -1.079 | 0.48551 | -0.12047 |
| 12 | -3.3479 | -0.17773 | -9.1E-04 | 0.018697 | 9.22E-04 | -0.00516 | 0.002111 | -3.6E-04 |
| 13 | -2.3649 | -0.21017 | 0.099381 | -0.03259 | 0.006625 | -7.4E-04 | 3.07E-05 | 1.49E-06 |

| surface | A18 |
|---|---|
| 1 | -5.4E-06 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 6 | 0 |
| 7 | 0.78425 |
| 8 | -0.92737 |
| 9 | -0.10254 |
| 10 | -0.02098 |
| 11 | 0.012392 |
| 12 | 2.26E-05 |
| 13 | -1.4E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.06 | mm | 0.0245 | printed | lens table of Embodiment 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 50.76 | mm | 0.406 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | 7.57 | mm | 0.0606 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 2.25 | mm | 0.018 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | -3.57 | mm | 0.0286 | printed | lens table of Embodiment 5 in text.md |
| f_element5 | focal length of element 5 in air |  | 2.95 | mm | 0.0236 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element6` (calculated
  51.5381). The patent means something else, or the number was misread.
- K of surface 7: the file had 0. The patent prints 1.6145.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
