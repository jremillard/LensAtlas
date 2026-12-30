# Camera module lens, 3 elements, 4.6 mm, f/2.8

- lens: US6466377B1/example-6
- source: US6466377B1
- example: Example 6 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2.8
- half_field_deg: 25.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 4.6 mm at f/2.8, with a half field of 25.9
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
- Half field: 25.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.23 | air | stop |
| 2 | -2.852 | 1 | 1.49 / 57.8 | element 1, asphere |
| 3 | -1.087 | 0.1 | air | asphere |
| 4 | 2.953 | 0.8 | 1.62 / 24 | element 2, asphere |
| 5 | 1.029 | 0.68 | air | asphere |
| 6 | 166.826 | 1.46 | 1.49 / 57.8 | element 3, asphere |
| 7 | -2.399 | 0 | air | asphere |
| 8 | infinity | 1.95 | 1.52 | cover glass |
| 9 | infinity | 1.8332 | air | cover glass, to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 5.929735 | -9.99786E-03 | -2.925155E-02 | 1.235172E-02 | 0 |
| 3 | -2.3603 | -5.814863E-02 | -1.559045E-02 | -1.938904E-03 | 0 |
| 4 | -15.38654 | -3.498282E-03 | -6.414351E-03 | 3.725098E-03 | 0 |
| 5 | -3.993883 | -8.26172E-03 | -2.446294E-03 | 2.020822E-03 | 0 |
| 6 | 0 | -1.754035E-02 | 8.25534E-03 | -7.942635E-05 | 0 |
| 7 | -0.5831106 | 2.566225E-03 | -2.035686E-03 | 1.209266E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.078 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 1.8332 | mm | 0.12 | printed | Example 6 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 3 | mm | 0.048 | printed | Example 6 in text.md |
| f_element2 | focal length of element 2 | surfaces 4 and 5 | -3.03 | mm | 0.048 | printed | Example 6 in text.md |
| f_element3 | focal length of element 3 | surfaces 6 and 7 | 4.8 | mm | 0.077 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
