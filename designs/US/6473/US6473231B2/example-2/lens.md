# Zoom lens, 12 elements, 1 to 9.77 mm, f/1.85 to 2.57

- lens: US6473231B2/example-2
- source: US6473231B2
- example: Numerical example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.77
- f_number: 1.85 to 2.57
- half_field_deg: 29.7 to 3.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system having
image stabilizing function". It has 12 elements and 3 aspheric surfaces. The focal length is 1 to
9.77 mm at f/1.85 to 2.57, with a half field of 29.7 to 3.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 29.7 | 0.13 | 2.51 | 1.42 | 0.2779118 |
| 2 | 4.61 | not given | not given | 1.94 | 0.7 | 0.6 | 1.083938 |
| 3 | 9.77 | 2.57 | 3.35 | 2.45 | 0.19 | 1.48 | 0.208826 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.041 | 0.17 | 1.80518 / 25.4 | element 1 |
| 2 | 3.662 | 1.19 | 1.69679 / 55.5 | element 2 |
| 3 | -15.896 | 0.04 | air |  |
| 4 | 2.995 | 0.59 | 1.77249 / 49.6 | element 3 |
| 5 | 6.384 | d5 | air |  |
| 6 | 4.213 | 0.14 | 1.88299 / 40.8 | element 4 |
| 7 | 0.999 | 0.52 | air |  |
| 8 | -1.184 | 0.12 | 1.69679 / 55.5 | element 5 |
| 9 | 1.425 | 0.42 | 1.84666 / 23.8 | element 6 |
| 10 | -14.838 | d10 | air |  |
| 11 | infinity | 0.33 | air | stop |
| 12 | 1.485 | 0.7 | 1.6691 / 55.4 | element 7, asphere |
| 13 | -15.967 | 0.03 | air |  |
| 14 | 2.006 | 0.14 | 1.84666 / 23.8 | element 8 |
| 15 | 1.169 | 0.24 | air |  |
| 16 | 2.449 | 0.35 | 1.58312 / 59.4 | element 9 |
| 17 | 4.14 | d17 | air | asphere |
| 18 | 2.346 | 0.63 | 1.58913 / 61.2 | element 10, asphere |
| 19 | -1.584 | 0.12 | 1.84666 / 23.8 | element 11 |
| 20 | -3.394 | 0.7 | air |  |
| 21 | infinity | 0.86 | 1.51633 / 64.1 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -2.933 | 7.01E-02 | -1.269E-02 | -4.76E-03 | 3.375E-03 |
| 17 | -49.36 | 7.49E-02 | -3.698E-02 | 7.116E-03 | 0 |
| 18 | -4.241 | 3.389E-02 | -9.367E-03 | 1.652E-02 | -5.909E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.14 | printed | Numerical example 2 in text.md |
| f_2 | focal length | position 2 | 4.61 | mm | 0.14 | printed | Numerical example 2 in text.md |
| f_3 | focal length | position 3 | 9.77 | mm | 0.14 | printed | Numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of aspheric terms names surface 13. It is 18, the third surface with an asterisk: with
  it the light is sharp over the whole field.
- The space behind surface 17 and the distance of the image always add up to the same length: the
  last lens moves to focus, the image stays in place.
- The focal lengths follow from the table within 0.4 percent.
- All lengths are given for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
