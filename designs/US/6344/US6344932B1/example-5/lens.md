# Zoom lens, 12 elements, 1 to 11.74 mm, f/1.65 to 2.91

- lens: US6344932B1/example-5
- source: US6344932B1
- example: Example 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.74
- f_number: 1.65 to 2.91
- half_field_deg: 28.25 to 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 12 elements and 3 aspheric surfaces. The focal length is 1 to 11.74 mm at f/1.65 to
2.91, with a half field of 28.25 to 2.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.25 | 0.12 | 3.11 | 1.5 | 1.19 | 0.3494057 |
| 2 | 6.42 | not given | not given | 2.45 | 0.79 | 0.65 | 2.04 | 0.3427883 |
| 3 | 11.74 | 2.91 | 2.6 | 2.89 | 0.35 | 1.7 | 0.99 | 0.3420007 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.586 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 3.892 | 1.24 | 1.696797 / 55.5 | element 2 |
| 3 | -42.787 | 0.04 | air |  |
| 4 | 3.272 | 0.64 | 1.603112 / 60.6 | element 3 |
| 5 | 7.569 | d5 | air |  |
| 6 | 7.455 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 1.083 | 0.53 | air |  |
| 8 | -1.578 | 0.28 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 1.393 | 0.4 | 1.84666 / 23.8 | element 6 |
| 10 | 38.755 | d10 | air |  |
| 11 | infinity | 0.19 | air | stop |
| 12 | 1.705 | 0.92 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -4.019 | 0.12 | 1.84666 / 23.8 | element 8 |
| 14 | -4.815 | 0.04 | air |  |
| 15 | 2.346 | 0.13 | 1.84666 / 25.2 | element 9 |
| 16 | 1.529 | d16 | air |  |
| 17 | 2.684 | 0.61 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -2.037 | 0.12 | 1.84666 / 23.8 | element 11 |
| 19 | -4.083 | d19 | air |  |
| 20 | infinity | 0.71 | 1.51633 / 64.1 | element 12 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -1.38194 | -2.81718E-02 | -1.42572E-01 | 2.91703E-01 | -5.34313E-01 | 5.00674E-01 |
| 12 | -0.0827105 | -3.56699E-02 | -1.36587E-04 | -2.62035E-03 | 4.54823E-05 | 0 |
| 17 | -16.7686 | 8.76614E-02 | -4.78988E-02 | -2.91551E-02 | 6.7982E-02 | -2.93587E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.12 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 6.42 | mm | 0.12 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 11.74 | mm | 0.12 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints k = -1.67686 for surface 17. The power of ten is lost: with k = -16.7686 the light
  comes to a focus at all three positions, and the other examples have -11 to -15 at this surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
