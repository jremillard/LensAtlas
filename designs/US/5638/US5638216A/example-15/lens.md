# Zoom lens, 9 elements, 1 to 11.4 mm, f/1.8 to 2.7

- lens: US5638216A/example-15
- source: US5638216A
- example: Example 15 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.4
- f_number: 1.8 to 2.7
- half_field_deg: 30.65 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 11.4 mm at f/1.8 to 2.7, with a half field of 30.65 to 3 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 30.65 | 0.16 | 3.68 | 1.35 | 1.85 | 0.1574767 |
| 2 | 3.48 | not given | not given | 2.32 | 1.53 | 0.46 | 2.75 | 0.1508272 |
| 3 | 11.4 | 2.7 | 3 | 3.59 | 0.26 | 1.35 | 1.85 | 0.1446306 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.044 | 0.2222 | 1.80518 / 25.4 | element 1 |
| 2 | 4.1639 | 1.0185 | 1.60311 / 60.7 | element 2 |
| 3 | -119.295 | 0.037 | air |  |
| 4 | 3.6632 | 0.5556 | 1.6968 / 55.5 | element 3 |
| 5 | 8.7398 | d5 | air |  |
| 6 | 4.2892 | 0.0926 | 1.7725 / 49.6 | element 4 |
| 7 | 0.9801 | 0.6119 | air |  |
| 8 | -1.7759 | 0.0926 | 1.6968 / 55.5 | element 5 |
| 9 | 4.7096 | 0.2037 | air |  |
| 10 | 3.3715 | 0.2963 | 1.84666 / 23.8 | element 6 |
| 11 | -85.1174 | d11 | air |  |
| 12 | infinity | 0.2037 | air | stop |
| 13 | 2.676 | 0.5556 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -10.0581 | d14 | air |  |
| 15 | 2.9875 | 0.0926 | 1.84666 / 23.8 | element 8 |
| 16 | 1.4119 | 0.0696 | air |  |
| 17 | 1.6419 | 0.7222 | 1.58313 / 59.4 | element 9 |
| 18 | -3.442 | d18 | air | asphere |
| 19 | infinity | 0.9815 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 2.2575 | -2.7322E-02 | -4.8957E-03 | -4.7115E-03 | 8.1345E-04 |
| 18 | 2.6314 | 4.412E-03 | -3.8176E-03 | -1.2067E-02 | 3.2148E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 15 in text.md |
| f_2 | focal length | position 2 | 3.48 | mm | 0.0139 | printed | Example 15 in text.md |
| f_3 | focal length | position 3 | 11.4 | mm | 0.0456 | printed | Example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last aspheric term of surface 18 is printed with a minus sign; with a plus sign the light
  meets six times better (1.1 instead of 6.1 thousandths of the focal length), so the plus sign is
  used.
- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
