# Camera lens for mobile phones, 1 element, 3.55 mm, f/2.8

- lens: US6507443B2/table-1
- source: US6507443B2
- example: TABLES 1 and 2 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

One lens of acrylic plastic for the camera of a mobile phone, by Toshiba.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -62.898 | 1.8 | 1.49115 / 57.5 | element 1, asphere |
| 3 | -1.719 | 0.5 | air | asphere |
| 4 | infinity | 3.126 | air | field stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -99 | -5.045E-02 | 1.65E-02 | 2.65E-02 |
| 3 | 0.257 | 4.314E-02 | -2.78E-02 | 1.25E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.018 | printed | text.md, paragraph (9) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4 is a second opening, the field stop. It holds back light from outside the picture.
- The picture is 3.6 x 2.7 mm, with 56 degrees across and 70 degrees from corner to corner.
- K is the usual conic constant: with it the light on the axis comes together. Read as 1 + K, as some
  patents print it, the light does not.
- Free diameters of the surfaces 1 to 4: 1.25, 1.27, 2.47 and 2.87 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
