# Camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-9
- source: US12204076B2
- example: Example 9, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14
- f_number: 2.8
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Corephotonics from a patent on folded telephoto lenses for telephones. It has 5
elements and 7 aspheric surfaces. The focal length is 14 mm at f/2.8, with a half field of 13
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13 degrees.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 3.721 | 1.4878 | 1.544 / 56.1 | element 1 |
| 2 | even asphere | -27.76 | 0.3032 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | even asphere | 14.817 | 0.4773 | 1.632 / 23.3 | element 2 |
| 5 | even asphere | 4.489 | 0.6317 | air |  |
| 6 | sphere | infinity | 2.4 | 1.516 / 64.1 | prism |
| 7 | sphere | infinity | -2.4 | mirror | element 3 |
| 8 | sphere | infinity | -1.3966 | air |  |
| 9 | even asphere | 8.022 | -0.4773 | 1.544 / 56.1 | element 4 |
| 10 | even asphere | -14.55 | -0.5606 | air |  |
| 11 | even asphere | -18.05 | -1.3308 | 1.632 / 23.3 | element 5 |
| 12 | even asphere | 368.617 | -1.0966 | air |  |
| 13 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 14 | sphere | infinity | -0.9381 | air | to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.91094E-03 | -5.17947E-05 | 0 |
| 4 | 0 | -1.65783E-03 | 5.49257E-04 | -3.70457E-05 |
| 5 | 0 | -1.04395E-03 | 7.46179E-04 | 3.78305E-05 |
| 9 | 0 | 1.55699E-02 | 6.84117E-05 | 0 |
| 10 | 0 | 1.21357E-02 | 4.42811E-04 | -3.81887E-05 |
| 11 | 0 | 4.16689E-03 | 7.89754E-04 | 0 |
| 12 | 0 | 5.29754E-03 | 1.384E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- Table 9E repeats the numbers of another example (-0.8218 mm at infinity, the lens table has
  -0.9381 mm). So the setting for a near object is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
