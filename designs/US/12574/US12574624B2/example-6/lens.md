# Telephoto lens, 7 elements, 16.79 mm, f/2.872

- lens: US12574624B2/example-6
- source: US12574624B2
- example: Example 6, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.79
- f_number: 2.872
- half_field_deg: 9.395
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Samsung Electronics from a patent on folded telephoto lenses for telephones. It
has 7 elements and 4 aspheric surfaces. The focal length is 16.79 mm at f/2.872, with a half field
of 9.395 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.395 degrees.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | 4.46972 | 1.42806 | 1.744 / 44.9 | element 1 |
| 3 | sphere | 26.81334 | 0.16532 | air |  |
| 4 | sphere | 11.69539 | 0.69575 | 1.94593 / 17.98 | element 2 |
| 5 | sphere | 5.381 | 0.3 | air |  |
| 6 | even asphere | 13.14997 | 0.65009 | 1.67074 / 19.24 | element 3 |
| 7 | even asphere | -18.71445 | 0.11079 | air |  |
| 8 | even asphere | -17.60577 | 0.35 | 1.61444 / 25.94 | element 4 |
| 9 | even asphere | 7.27892 | 1.5 | air |  |
| 10 | sphere | infinity | 1.8 | 1.8061 / 40.73 | prism |
| 11 | sphere | infinity | -1.8 | mirror | element 5 |
| 12 | sphere | infinity | -0.4 | air |  |
| 13 | sphere | infinity | -3.6 | 1.5168 / 64.17 | prism |
| 14 | sphere | infinity | 2.8 | mirror | element 6 |
| 15 | sphere | infinity | -1.4 | mirror | element 7 |
| 16 | sphere | infinity | -2.0029 | air | to the image |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 29.654 | 1.71245E-03 | -7.1076E-03 | 7.93882E-03 | -4.94674E-03 | 1.88412E-03 | -4.55793E-04 | 6.87166E-05 | -5.88568E-06 | 2.16835E-07 |
| 7 | 10.4376 | -7.02775E-03 | 2.47936E-03 | 6.54277E-03 | -8.03284E-03 | 4.31713E-03 | -1.34264E-03 | 2.53302E-04 | -2.7055E-05 | 1.25311E-06 |
| 8 | -0.433088 | -2.27348E-02 | 3.19183E-02 | -2.66369E-02 | 1.42199E-02 | -5.21168E-03 | 1.30264E-03 | -2.07019E-04 | 1.83835E-05 | -6.80453E-07 |
| 9 | 9.83118 | -9.98966E-03 | 1.94378E-02 | -2.27085E-02 | 1.59888E-02 | -7.26017E-03 | 2.1556E-03 | -4.05645E-04 | 4.38516E-05 | -2.07809E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.79 | mm | 0.0672 | printed | lens table of Example 6 in text.md |
| f_e1 | focal length of element 1 |  | 6.981 | mm | 0.07 | printed | table 17 |
| f_e2 | focal length of element 2 |  | -10.994 | mm | 0.11 | printed | table 17 |
| f_e3 | focal length of element 3 |  | 11.471 | mm | 0.115 | printed | table 17 |
| f_e4 | focal length of element 4 |  | -8.261 | mm | 0.083 | printed | table 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 0.0015 mm in the image row: a last small shift of the image plane. It is included
  in the last distance.
- The light path is folded by a prism with one reflection and then by a second prism with two. The
  surfaces are listed as printed; after an odd number of reflections the distances are negative. The
  patent prints the indices there with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
