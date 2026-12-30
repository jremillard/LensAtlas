# Zoom lens, 7 elements, 1 to 7.63 mm, f/2.05 to 2.85

- lens: US5430576A/example-1
- source: US5430576A
- example: Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.63
- f_number: 2.05 to 2.85
- half_field_deg: 26.2 to 3.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 7 elements
and 5 aspheric surfaces. The focal length is 1 to 7.63 mm at f/2.05 to 2.85, with a half field of
26.2 to 3.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 26.2 | 0.24 | 2.94 | 1.14 | 1.010223 |
| 2 | 3.03 | not given | not given | 1.96 | 1.22 | 0.61 | 1.547545 |
| 3 | 7.63 | 2.85 | 3.7 | 2.97 | 0.21 | 1.26 | 0.8958472 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0209 | 0.1538 | 1.80518 / 25.4 | element 1 |
| 2 | 2.0522 | 0.0769 | air |  |
| 3 | 2.0963 | 0.8154 | 1.60311 / 60.7 | element 2 |
| 4 | -14.4798 | d4 | air | asphere |
| 5 | -1.9074 | 0.0923 | 1.804 / 46.6 | element 3, asphere |
| 6 | 0.8145 | 0.2846 | air | asphere |
| 7 | 1.8666 | 0.2615 | 1.84666 / 23.9 | element 4 |
| 8 | 15.3846 | d8 | air |  |
| 9 | infinity | 0.18 | air | stop |
| 10 | 1.9565 | 0.4154 | 1.58913 / 61.2 | element 5, asphere |
| 11 | -35.8587 | d11 | air |  |
| 12 | 2.553 | 0.0923 | 1.84666 / 23.9 | element 6 |
| 13 | 1.1709 | 0.0431 | air |  |
| 14 | 1.3388 | 0.5385 | 1.60311 / 60.7 | element 7 |
| 15 | -2.9259 | 0.6154 | air | asphere |
| 16 | infinity | 0.8615 | 1.51633 / 64.1 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 1.08935 | 3.90611E-03 | -7.1026E-04 | 2.06592E-04 |
| 5 | 0 | 8.98408E-02 | 1.40631E-01 | -1.87998E-01 |
| 6 | -1.55509 | 7.93396E-02 | 3.52572E-01 | -5.22655E-01 |
| 10 | 0 | -2.66532E-02 | 6.72653E-03 | -1.35897E-02 |
| 15 | 0 | 1.6845E-03 | 6.87675E-03 | -7.4739E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 3.03 | mm | 0.0121 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 7.63 | mm | 0.0305 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- The radius of surface 10 is printed as -1.9565. Used here: 1.9565. With the plus sign all three
  focal lengths fit within 0.3 %, the image stays in place and the light on the axis is sharp; with
  the minus sign the first focal length is 12.6.
- The table was read by an AI from the text of the patent and traced before it was taken.
