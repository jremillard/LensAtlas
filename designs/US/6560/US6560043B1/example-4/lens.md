# Camera module lens, 3 elements, 4.601 mm, f/2.8

- lens: US6560043B1/example-4
- source: US6560043B1
- example: Example 4 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.601
- f_number: 2.8
- half_field_deg: 27.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 4.601 mm at f/2.8, with a half field of 27.45
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | aperture plate |
| 2 | -3.3 | 1.5 | 1.52 / 56 | element 1, asphere |
| 3 | -2.358 | 0.1 | air | asphere |
| 4 | infinity | 0.425 | air | stop |
| 5 | 3.798 | 0.75 | 1.62 / 24 | element 2, asphere |
| 6 | 1.162 | 0.25 | air | asphere |
| 7 | 2.456 | 1.15 | 1.52 / 56 | element 3, asphere |
| 8 | -2.254 | 4.8588 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -3.997346 | 5.679938E-02 | -4.655795E-03 | 4.817045E-03 |
| 3 | -7.136375 | 5.26196E-02 | 0 | 0 |
| 5 | -1.998324 | 0 | 0 | 0 |
| 6 | -4.037446 | 0 | 0 | 0 |
| 7 | -11.65261 | -1.692344E-02 | 7.483576E-03 | -1.174312E-03 |
| 8 | -0.2900114 | -3.126908E-03 | -4.650835E-04 | 3.698844E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.601 | mm | 0.078 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 4.8588 | mm | 0.12 | printed | Example 4 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 10.34 | mm | 0.165 | printed | Example 4 in text.md |
| f_element2 | focal length of element 2 | surfaces 5 and 6 | -3.03 | mm | 0.048 | printed | Example 4 in text.md |
| f_element3 | focal length of element 3 | surfaces 7 and 8 | 2.48 | mm | 0.04 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- **Doubtful values:** the aspheric terms. As printed, the axis rays at f/2.8 miss each other by 0.8
  mm. The lens is sharp with K = +3.997 on surface 2 or with K = -2.900 on surface 8, but nothing in
  the text says which of the two is misprinted. The numbers are as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
