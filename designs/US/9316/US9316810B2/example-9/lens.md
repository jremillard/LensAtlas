# Folded phone telephoto lens, 4 elements, 14 mm, f/2.8

- lens: US9316810B2/example-9
- source: US9316810B2
- example: Example 9, Tables 9A to 9D, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14
- f_number: 2.8
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: AI

## Description

A flat telephoto lens by Apple for phones. A glass prism behind the first two lenses turns the light
by 90 degrees, so that the long lens lies along the phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.721 | 1.4878 | 1.544 / 56.1 | element 1 |
| 2 | -27.76 | 0.3032 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 14.817 | 0.4773 | 1.632 / 23.3 | element 2, asphere |
| 5 | 4.489 | 0.6317 | air | asphere |
| 6 | infinity | 2.4 | 1.516 / 64.1 | prism |
| 7 | infinity | 2.4 | 1.516 / 64.1 | prism, fold mirror |
| 8 | infinity | 1.3966 | air |  |
| 9 | -8.022 | 0.4773 | 1.544 / 56.1 | element 3, asphere |
| 10 | 14.55 | 0.5606 | air | asphere |
| 11 | 18.05 | 1.3308 | 1.632 / 23.3 | element 4, asphere |
| 12 | -368.617 | 1.0966 | air | asphere |
| 13 | infinity | 0.3 | 1.516 / 64.1 | filter |
| 14 | infinity | 0.9381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.91094E-03 | -5.17947E-05 | 0 |
| 4 | 0 | -1.65783E-03 | 5.49257E-04 | -3.70457E-05 |
| 5 | 0 | -1.04395E-03 | 7.46179E-04 | 3.78305E-05 |
| 9 | 0 | -1.55699E-02 | -6.84117E-05 | 0 |
| 10 | 0 | -1.21357E-02 | -4.42811E-04 | 3.81887E-05 |
| 11 | 0 | -4.16689E-03 | -7.89754E-04 | 0 |
| 12 | 0 | -5.29754E-03 | -1.384E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | lens table of Example 9, Tables 9A to 9D in text.md |
| im | paraxial image distance from the last surface |  | 0.9381 | mm | 0.06 | printed | last thickness of the table |
| total_length | surface 1 to the image, along the light |  | 13.8 | mm | 0.01 | printed | Table 9A in text.md: TTL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: the mirror at surface 7 stands straight across the light, and the signs of
  all radii, distances and aspheric terms behind it are turned round. In the patent the mirror is
  tilted by 45 degrees.
- Table 9E (near object at 1000 mm) prints the distances 0.8218 and 1.0159 of example 8, which do
  not fit the last thickness 0.9381 of this example. Only the setting at infinity is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
