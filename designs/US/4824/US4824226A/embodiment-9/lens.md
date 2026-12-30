# Zoom lens, 16 elements, 10.2 to 58.2 mm, f/1.65 to 2.29

- lens: US4824226A/embodiment-9
- source: US4824226A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.2 to 58.2
- f_number: 1.65 to 2.29
- half_field_deg: 21.945 to 4.075
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system for video
camera". It has 16 elements with spherical surfaces only. The focal length is 10.2 to 58.2 mm at
f/1.65 to 2.29, with a half field of 21.945 to 4.075 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 10.2 | 1.65 | 21.945 | 1 | 18.795 | 5.332 | 7.61075 |
| 2 | 24 | not given | not given | 12.009 | 6.909 | 6.209 | 7.610033 |
| 3 | 58.2 | 2.29 | 4.075 | 18.927 | 4.5 | 1.7 | 7.610238 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.88512 | 1.3 | 1.80518 / 25.43 | element 1 |
| 2 | 26.62308 | 5 | 1.67 / 57.07 | element 2 |
| 3 | -339.86208 | 0.1 | air |  |
| 4 | 32.52744 | 3.3 | 1.67 / 57.05 | element 3 |
| 5 | 144.51131 | d5 | air |  |
| 6 | 34.46516 | 0.8 | 1.7725 / 49.77 | element 4 |
| 7 | 11.88443 | 2.4 | air |  |
| 8 | -15.41852 | 0.8 | 1.713 / 53.93 | element 5 |
| 9 | 11.33338 | 3 | 1.80518 / 25.43 | element 6 |
| 10 | 174.68456 | d10 | air |  |
| 11 | -19.0436 | 0.9 | 1.805 / 40.97 | element 7 |
| 12 | -121.38771 | d12 | air |  |
| 13 | 289.67329 | 3.5 | 1.5168 / 64.12 | element 8 |
| 14 | -22.11 | 0.1 | air |  |
| 15 | 51.52945 | 3 | 1.5168 / 64.12 | element 9 |
| 16 | -53.31625 | 0.2 | air |  |
| 17 | infinity | 5 | 1.5168 / 64.12 | element 10 |
| 18 | infinity | 1.5 | air |  |
| 19 | infinity | 2 | air | stop |
| 20 | 23.38174 | 3.8 | 1.713 / 53.93 | element 11 |
| 21 | 1029.52683 | 2.1 | air |  |
| 22 | -24.94138 | 0.8 | 1.80741 / 31.59 | element 12 |
| 23 | -255.50616 | 7.3 | air |  |
| 24 | 51.57606 | 4 | 1.6935 / 50.29 | element 13 |
| 25 | -33.78966 | 0.48 | air |  |
| 26 | 24.04665 | 0.8 | 1.80518 / 25.43 | element 14 |
| 27 | 11.31374 | 3.14 | air |  |
| 28 | 16.4923 | 3.8 | 1.72 / 50.31 | element 15 |
| 29 | 132.83665 | 5.14 | air |  |
| 30 | infinity | 5.5 | 1.5168 / 64.12 | element 16 |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.2 | mm | 0.0408 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 10.299). The
  table prints 10.2; Embodiment 8 with the same field and the same other focal lengths prints 10.3,
  so 10.2 is probably a misprint.
- The radius of surface 1 is printed as 59.88512. With 58.88512, one digit changed, the first group
  has the focal length 38.168 of Embodiments 1 to 4 and 8, the image stays in place and the focal
  lengths are 10.30, 24.00 and 58.20.
- The table was read by an AI from the text of the patent and traced before it was taken.
