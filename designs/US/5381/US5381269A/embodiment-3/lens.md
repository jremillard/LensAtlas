# Zoom lens, 4 elements, 35.01 to 79.87 mm, f/16 to 8.31

- lens: US5381269A/embodiment-3
- source: US5381269A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.01 to 79.87
- f_number: 16 to 8.31
- half_field_deg: 32 to 14
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 4 elements and 1 aspheric
surface. The focal length is 35.01 to 79.87 mm at f/16 to 8.31, with a half field of 32 to 14
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are printed with three decimals and without a wavelength. The same company gives them
  at the e line (546.1 nm) in sister patents.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The aspheric terms D and E belong to y^4 and y^6.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d2 | d8 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 79.87 | 16 | 2.766 | 64.72 | 14 |
| 2 | 52.93 | 11.4 | 8.072 | 46.02 | not given |
| 3 | 35.01 | 8.31 | 16.113 | 33.6 | 32 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2193.85 | 3 | 1.498 / 67 | element 1 |
| 2 | 17.16 | d2 | air |  |
| 3 | 12.95 | 7.48 | 1.772 / 49.7 | element 2 |
| 4 | -51.994 | 1.5 | 1.847 / 23.8 | element 3 |
| 5 | 77.152 | 5.43 | air |  |
| 6 | -12.8093 | 2.924 | 1.847 / 23.8 | element 4, asphere |
| 7 | -17.606 | 0 | air |  |
| 8 | infinity | d8 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0.34475 | -4.711E-05 | -1.009E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 79.87 | mm | 0.3 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 64.72 | mm | 0.35 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 52.93 | mm | 0.3 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.02 | mm | 0.35 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 35.01 | mm | 0.3 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 33.6 | mm | 0.35 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the field of 32 to 14 degrees for a "fourth embodiment"; the patent has three, and
  focal lengths and F-numbers are those of this one.
- The indices have three decimals only, so the focal lengths are 0.15 to 0.6 % longer than printed.
- The patent also prints the best focus in front of the paraxial one ("best focus"); the real rays
  show the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
