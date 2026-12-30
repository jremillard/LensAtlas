# Small wide-angle lens, 3 elements, 1.24 mm, f/2.85

- lens: US7471465B2/example-3
- source: US7471465B2
- example: Example 3, tables 1, 2 and 11, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.24
- f_number: 2.85
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A small wide-angle lens by Alps Electric from the patent "Optical apparatus", for cameras in cars
and for surveillance. It has 3 elements and sees 90 degrees horizontally.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.992 | 0.7 | 1.5251 / 56.3 | element 1, asphere |
| 2 | 1.645 | 0.1 | air | asphere |
| 3 | 2.147 | 2.616 | 1.6073 / 26.6 | element 2, asphere |
| 4 | 3.053 | 0.05 | air |  |
| 5 | infinity | 0.05 | air | stop |
| 6 | 1.028 | 2.553 | 1.5251 / 56.3 | element 3, asphere |
| 7 | -1.038 | 0.79 | air | asphere |
| 8 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 9 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.126E-02 | 3.624E-03 | 2.353E-03 | -5.696E-04 |
| 2 | -3.878 | -8.422E-03 | -3.357E-02 | 7.859E-02 | -3.712E-02 |
| 3 | 0.4022 | -1.478E-02 | 4.768E-03 | 4.414E-02 | -3.131E-02 |
| 6 | 0.0282 | -1.759E-01 | 1.753E-01 | -2.536E+00 | 7.378E+00 |
| 7 | -1.4571 | 9.776E-02 | -5.552E-04 | 2.96E-02 | 3.433E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.01 | printed | lens table of Example 3, tables 1, 2 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 7 is printed as -9.776E-02. With it the light is spread over 40 µm in the picture,
  with +9.776E-02 over 1 µm. The minus sign is a misprint and is left out here.
- The table was read by an AI from the text of the patent and traced before it was taken.
