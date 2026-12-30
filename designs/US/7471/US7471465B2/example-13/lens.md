# Small fisheye lens, 6 elements, 0.8 mm, f/2.85

- lens: US7471465B2/example-13
- source: US7471465B2
- example: Example 13, tables 5, 6 and 11, in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 2.85
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A small fisheye lens by Alps Electric from the patent "Optical apparatus", for cameras in cars and
for surveillance. It has 6 elements and sees 190 degrees horizontally.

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
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.029 | 1.2 | 1.6968 / 55.5 | element 1 |
| 2 | 10.081 | 4.906 | air |  |
| 3 | 86.782 | 0.95 | 1.5251 / 56.3 | element 2, asphere |
| 4 | 4.296 | 2.724 | air | asphere |
| 5 | -11.332 | 0.85 | 1.5251 / 56.3 | element 3, asphere |
| 6 | 1.983 | 0.727 | air | asphere |
| 7 | 4.036 | 4.177 | 1.8467 / 23.8 | element 4 |
| 8 | -27.917 | 1.652 | air |  |
| 9 | infinity | 0.7 | 1.8467 / 23.8 | element 5 |
| 10 | 4.556 | 0.1 | air |  |
| 11 | 1.891 | 2.983 | 1.5917 / 60.6 | stop, element 6, asphere |
| 12 | -1.669 | 0.815 | air | asphere |
| 13 | infinity | 0.5 | 1.5163 / 64.1 | cover glass |
| 14 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.05E-07 | 7.816E-08 | 3.559E-09 | -1.64E-12 |
| 4 | -0.7555 | 1.292E-03 | 4.341E-05 | 7.132E-06 | -9.406E-07 |
| 5 | 0 | -9.344E-06 | -1.547E-06 | -9.425E-08 | -2.194E-08 |
| 6 | -1.4233 | -2.058E-03 | 5.929E-04 | 3.718E-05 | -2.401E-06 |
| 11 | 1.4511 | -7.684E-02 | 3.978E-02 | -4.413E-02 | 0 |
| 12 | -0.7698 | 3.193E-02 | 3.816E-03 | -1.947E-03 | 2.28E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8 | mm | 0.01 | printed | lens table of Example 13, tables 5, 6 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies on surface 11: the text gives the distance from stop to lens as 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
