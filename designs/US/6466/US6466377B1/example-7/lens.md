# Camera module lens, 3 elements, 4.21 mm, f/2.8

- lens: US6466377B1/example-7
- source: US6466377B1
- example: Example 7 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.8
- half_field_deg: 29.65
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 4.21 mm at f/2.8, with a half field of 29.65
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
- Half field: 29.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -2.979 | 1 | 1.49 / 57.8 | element 1, asphere |
| 3 | -1.153 | 0.05 | air | asphere |
| 4 | 65.072 | 0.6 | 1.58 / 30 | element 2, asphere |
| 5 | 1.283 | 0.35 | air | asphere |
| 6 | -14.298 | 1.35 | 1.59 / 61.3 | element 3, asphere |
| 7 | -1.69 | 0 | air | asphere |
| 8 | infinity | 1.95 | 1.52 | cover glass |
| 9 | infinity | 3.5888 | air | cover glass, to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 11.71866 | 1.225985E-01 | -1.447614E-01 | 2.211246E-01 | 6.43826E-03 |
| 3 | -3.436575 | -1.147218E-01 | -2.605932E-02 | 1.055872E-02 | -3.24551E-02 |
| 4 | -258487.5 | -2.444967E-01 | -1.057055E-01 | 1.57257E-01 | -1.61684E-01 |
| 5 | -5.990517 | -1.093009E-01 | 3.616028E-02 | -3.995775E-03 | -2.96384E-03 |
| 6 | 45.77535 | 2.217574E-02 | -2.041625E-02 | 1.420966E-02 | -3.73569E-03 |
| 7 | -0.4955774 | -2.062264E-03 | 2.475431E-03 | -3.298729E-03 | 1.4834E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.072 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 3.5888 | mm | 0.12 | printed | Example 7 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 3.22 | mm | 0.052 | printed | Example 7 in text.md |
| f_element2 | focal length of element 2 | surfaces 4 and 5 | -2.24 | mm | 0.036 | printed | Example 7 in text.md |
| f_element3 | focal length of element 3 | surfaces 6 and 7 | 3.13 | mm | 0.05 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- **Misprint corrected:** index of the second lens 1.59 to 1.58, and the term d of surface 4 from
  -1.616840e-002 to -1.616840e-001. The first two lenses are those of example 2, which prints 1.58
  and -1.616840e-001. As printed, the axis rays at f/2.8 miss each other by 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
