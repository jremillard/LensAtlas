# Zoom lens, 9 elements, 25.5 to 49 mm, f/3.99 to 5.55

- lens: US5715097A/embodiment-5
- source: US5715097A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 49
- f_number: 3.99 to 5.55
- half_field_deg: 41.385 to 23.735
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 25.5 to 49 mm at f/3.99 to 5.55, with a half field of 41.385 to 23.735
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by κ = 1 + K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.99 | 41.385 | 23.00371 | 3.08299 | 8.94177 | 33.32364 |
| 2 | 35 | 4.71 | 31.93 | 11.77277 | 3.08299 | 0.76762 | 52.72873 |
| 3 | 49 | 5.55 | 23.735 | 0.96377 | 3.08299 | 12.15414 | 52.15121 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.5448 | 2.6507 | 1.67024 / 57.5 | element 1 |
| 2 | 15.059 | 5.85 | air | asphere |
| 3 | 32.6766 | 2.3412 | 1.79668 / 45.4 | element 2 |
| 4 | 22.8175 | 4.4493 | air |  |
| 5 | 23.5734 | 4.0233 | 1.73037 / 25.5 | element 3 |
| 6 | 41.2846 | d6 | air |  |
| 7 | 139.6614 | 2.1985 | 1.49782 / 82.5 | element 4 |
| 8 | -39.4137 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 19.7135 | 5 | 1.54813 / 45.9 | element 5 |
| 11 | -49.1562 | 0.9 | air |  |
| 12 | -25.9106 | 7.2 | 1.75692 / 31.6 | element 6 |
| 13 | 25.5963 | 1.75 | air |  |
| 14 | -76.4528 | 2.7159 | 1.59318 / 67.9 | element 7 |
| 15 | -17.1669 | 0.7 | air |  |
| 16 | -73.1646 | 2.0333 | 1.59318 / 67.9 | element 8 |
| 17 | -35.6707 | d17 | air |  |
| 18 | -48.1373 | 2 | 1.64 / 60 | element 9 |
| 19 | -65.2859 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4557 | -7.3809E-10 | 3.5998E-14 | -4.7697E-12 | 1.85E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 33.32364 | mm | 0.153 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.72873 | mm | 0.21 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 52.15121 | mm | 0.294 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
