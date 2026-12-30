# Camera module lens, 3 elements, 4.21 mm, f/2.8

- lens: US6466377B1/example-4
- source: US6466377B1
- example: Example 4 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 4.21 mm at f/2.8, with a half field of 30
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
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -2.051 | 1 | 1.49 / 57.8 | element 1, asphere |
| 3 | -1.165 | 0.05 | air | asphere |
| 4 | 4.982 | 0.55 | 1.62 / 24 | element 2, asphere |
| 5 | 1.813 | 0.4 | air | asphere |
| 6 | -2.652 | 1.15 | 1.49 / 57.8 | element 3, asphere |
| 7 | -1.449 | 0 | air | asphere |
| 8 | infinity | 1.95 | 1.52 | cover glass |
| 9 | infinity | 3.3515 | air | cover glass, to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 4.589549 | 1.103479E-01 | -7.527224E-02 | 9.629993E-02 | 8.042673E-02 |
| 3 | -2.220726 | -1.264583E-01 | 4.640025E-02 | -4.56213E-02 | -1.143194E-03 |
| 4 | -31.38802 | -1.992003E-01 | -4.300628E-03 | -1.111646E-02 | -2.305504E-02 |
| 5 | -5.158782 | -1.287441E-01 | 2.462945E-02 | -3.967208E-03 | 5.707421E-04 |
| 6 | -0.956635 | 5.079559E-02 | -3.786115E-02 | 1.115883E-02 | -1.416765E-03 |
| 7 | -0.5800868 | 4.369435E-03 | -1.43912E-02 | 5.728262E-03 | -1.183067E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.072 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 3.3515 | mm | 0.12 | printed | Example 4 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 3.98 | mm | 0.064 | printed | Example 4 in text.md |
| f_element2 | focal length of element 2 | surfaces 4 and 5 | -4.93 | mm | 0.079 | printed | Example 4 in text.md |
| f_element3 | focal length of element 3 | surfaces 6 and 7 | 4.91 | mm | 0.079 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
