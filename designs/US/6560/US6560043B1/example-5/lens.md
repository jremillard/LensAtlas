# Camera module lens, 3 elements, 4.613 mm, f/2.8

- lens: US6560043B1/example-5
- source: US6560043B1
- example: Example 5 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.613
- f_number: 2.8
- half_field_deg: 26.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 4.613 mm at f/2.8, with a half field of 26.7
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
- Half field: 26.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | air | aperture plate |
| 2 | -3.035 | 1.58 | 1.52 / 56 | element 1, asphere |
| 3 | -2.407 | 0.05 | air | asphere |
| 4 | infinity | 0.64 | air | stop |
| 5 | 3.063 | 0.81 | 1.59 / 30 | element 2, asphere |
| 6 | 0.974 | 0.24 | air | asphere |
| 7 | 1.963 | 1.53 | 1.52 / 56 | element 3, asphere |
| 8 | -2.378 | 4.8391 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 1.260039 | 5.567776E-02 | -4.946849E-03 | 2.815582E-04 |
| 3 | -6.682073 | 4.63025E-02 | 0 | 0 |
| 5 | -4.523719 | 0 | 0 | 0 |
| 6 | -3.153085 | 0 | 0 | 0 |
| 7 | -6.580016 | -2.089169E-02 | 1.778772E-02 | -3.035464E-03 |
| 8 | -0.429804 | 7.49139E-04 | -9.743472E-04 | 1.367406E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.613 | mm | 0.078 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 4.8391 | mm | 0.12 | printed | Example 5 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 12.1 | mm | 0.194 | printed | Example 5 in text.md |
| f_element2 | focal length of element 2 | surfaces 5 and 6 | -2.85 | mm | 0.046 | printed | Example 5 in text.md |
| f_element3 | focal length of element 3 | surfaces 7 and 8 | 2.36 | mm | 0.038 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
