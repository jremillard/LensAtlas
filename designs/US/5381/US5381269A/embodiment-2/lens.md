# Zoom lens, 4 elements, 35.01 to 79.96 mm, f/16 to 8.54

- lens: US5381269A/embodiment-2
- source: US5381269A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.01 to 79.96
- f_number: 16 to 8.54
- half_field_deg: 31.8 to 14.9
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 4 elements with spherical
surfaces only. The focal length is 35.01 to 79.96 mm at f/16 to 8.54, with a half field of 31.8 to
14.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are printed with three decimals and without a wavelength. The same company gives them
  at the e line (546.1 nm) in sister patents.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d2 | d8 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 79.96 | 16 | 2.779 | 63.32 | 14.9 |
| 2 | 52.9 | 11.5 | 9.951 | 45.55 | not given |
| 3 | 35.01 | 8.54 | 20.777 | 33.81 | 31.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 577.968 | 3 | 1.498 / 67 | element 1 |
| 2 | 19.897 | d2 | air |  |
| 3 | 14.684 | 8.102 | 1.772 / 49.7 | element 2 |
| 4 | -49.92 | 1.5 | 1.847 / 23.8 | element 3 |
| 5 | 127.413 | 5.937 | air |  |
| 6 | -13.821 | 3.796 | 1.847 / 23.8 | element 4 |
| 7 | -19.858 | 0 | air |  |
| 8 | infinity | d8 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 79.96 | mm | 0.3 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 63.32 | mm | 0.35 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 52.9 | mm | 0.3 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.55 | mm | 0.35 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 35.01 | mm | 0.3 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 33.81 | mm | 0.35 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices have three decimals only, so the focal lengths are 0.15 to 0.6 % longer than printed.
- The patent also prints the best focus in front of the paraxial one ("best focus"); the real rays
  show the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
