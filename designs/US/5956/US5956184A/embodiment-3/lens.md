# Zoom lens, 21 elements, 29 to 294 mm, f/3.6 to 5.71

- lens: US5956184A/embodiment-3
- source: US5956184A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29 to 294
- f_number: 3.6 to 5.71
- half_field_deg: 38 to 4.13
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system having high zoom ratio". It has
21 elements and 1 aspheric surface. The focal length is 29 to 294 mm at f/3.6 to 5.71, with a half
field of 38 to 4.13 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d24 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 38 | 0.7772 | 32.21311 | 12.05045 | 16.78082 | 48.70476 |
| 2 | 50 | not given | not given | 19.6451 | 18.83239 | 13.42225 | 12.66543 | 73.39708 |
| 3 | 150 | not given | not given | 67.97123 | 7.58883 | 22.69289 | 4.0099 | 114.68785 |
| 4 | 294 | 5.71 | 4.13 | 93.10784 | 1.06078 | 26.68005 | 2.15122 | 120.52279 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.2866 | 2 | 1.834 / 37.2 | element 1 |
| 2 | 77.6222 | 9 | 1.49782 / 82.52 | element 2 |
| 3 | 874.2148 | 0.1 | air |  |
| 4 | 89.2363 | 7.5 | 1.49782 / 82.52 | element 3 |
| 5 | 1121.9882 | d5 | air |  |
| 6 | 80.048 | 1.7 | 1.772789 / 49.45 | element 4, asphere |
| 7 | 19.9619 | 8.5 | air |  |
| 8 | -48.5813 | 1.5 | 1.772789 / 49.45 | element 5 |
| 9 | 53.2226 | 2.6311 | air |  |
| 10 | 42.4853 | 6 | 1.69911 / 27.83 | element 6 |
| 11 | -36.8847 | 1.2 | air |  |
| 12 | -24.9674 | 1.4 | 1.840421 / 43.35 | element 7 |
| 13 | -195.7426 | 2 | 1.69911 / 27.83 | element 8 |
| 14 | -77.0037 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 166.9274 | 4.5 | 1.5168 / 64.1 | element 9 |
| 17 | -46.5029 | 0.1 | air |  |
| 18 | 39.188 | 5.5 | 1.48749 / 70.41 | element 10 |
| 19 | -72.7124 | 1.7 | 1.834 / 37.2 | element 11 |
| 20 | 260.1685 | d20 | air |  |
| 21 | -59.2193 | 3 | 1.648311 / 33.75 | element 12 |
| 22 | -37.6253 | 0.5 | air |  |
| 23 | -31.8723 | 1.6 | 1.603001 / 65.42 | element 13 |
| 24 | -207.9433 | d24 | air |  |
| 25 | -322.6723 | 1.8 | 1.834 / 37.2 | element 14 |
| 26 | 56.5865 | 7 | 1.48749 / 70.41 | element 15 |
| 27 | -41.5345 | 0.1 | air |  |
| 28 | 42.6552 | 8 | 1.60311 / 60.64 | element 16 |
| 29 | -69.8327 | 0.1 | air |  |
| 30 | 73.8394 | 7 | 1.48749 / 70.41 | element 17 |
| 31 | -49.7852 | 2 | 1.834 / 37.2 | element 18 |
| 32 | 330.3786 | 2 | air |  |
| 33 | -186.4539 | 1.8 | 1.840421 / 43.35 | element 19 |
| 34 | 71.9768 | 5 | air |  |
| 35 | 220.6859 | 9 | 1.648311 / 33.75 | element 20 |
| 36 | -23.5808 | 1.7 | 1.840421 / 43.35 | element 21 |
| 37 | -103.6532 | d37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 3.31 | 2.6566E-06 | 1.268E-06 | 1.5633E-07 | 5.9634E-10 | -1.2483E-10 | -1.0046E-11 | 4.7232E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 48.70476 | mm | 0.174 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 73.39708 | mm | 0.3 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 114.68785 | mm | 0.9 | printed | Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 294 | mm | 1.18 | printed | Embodiment 3 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 120.52279 | mm | 1.764 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints F-number and field for the two ends only.
- The text prints C5 of surface 6 as 1.5633E-06. It is read as 0.15633E-06, as all other terms begin
  with 0: only then is the image sharp (50 times sharper).
- The table was read by an AI from the text of the patent and traced before it was taken.
