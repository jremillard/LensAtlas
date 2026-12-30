# Camera module lens, 3 elements, 4.21 mm, f/2.8

- lens: US6466377B1/example-5
- source: US6466377B1
- example: Example 5 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.8
- half_field_deg: 29.35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 4.21 mm at f/2.8, with a half field of 29.35
degrees.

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
- Half field: 29.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -2.47 | 1 | 1.49 / 57.8 | element 1, asphere |
| 3 | -1.108 | 0.05 | air | asphere |
| 4 | 2.333 | 0.55 | 1.62 / 24 | element 2, asphere |
| 5 | 1.03 | 0.57 | air | asphere |
| 6 | -5.923 | 1.15 | 1.49 / 57.8 | element 3, asphere |
| 7 | -1.718 | 0 | air | asphere |
| 8 | infinity | 1.95 | 1.52 | cover glass |
| 9 | infinity | 2.4991 | air | cover glass, to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 5.929735 | 5.751056E-02 | -7.249047E-02 | 9.709219E-02 | 0 |
| 3 | -2.3603 | -4.969801E-02 | -2.462469E-02 | 1.712321E-03 | 0 |
| 4 | -15.38654 | -5.238795E-02 | -3.970703E-02 | 1.667543E-02 | 0 |
| 5 | -3.993883 | -6.02032E-02 | 1.161353E-04 | -2.332736E-04 | 0 |
| 6 | 0 | 1.781465E-02 | -8.658776E-03 | -9.613677E-03 | 0 |
| 7 | -0.5831106 | -3.554645E-03 | -9.588639E-05 | -2.569281E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.072 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 2.4991 | mm | 0.12 | printed | Example 5 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 3.27 | mm | 0.052 | printed | Example 5 in text.md |
| f_element2 | focal length of element 2 | surfaces 4 and 5 | -3.55 | mm | 0.057 | printed | Example 5 in text.md |
| f_element3 | focal length of element 3 | surfaces 6 and 7 | 4.49 | mm | 0.072 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
