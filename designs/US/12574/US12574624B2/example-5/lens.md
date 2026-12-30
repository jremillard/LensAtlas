# Telephoto lens, 7 elements, 9.68 mm, f/2.847

- lens: US12574624B2/example-5
- source: US12574624B2
- example: Example 5, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.68
- f_number: 2.847
- half_field_deg: 13.195
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Samsung Electronics from a patent on folded telephoto lenses for telephones. It
has 7 elements and 8 aspheric surfaces. The focal length is 9.68 mm at f/2.847, with a half field of
13.195 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.195 degrees.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | even asphere | 4.81438 | 0.6689 | 1.5348 / 55.71 | element 1 |
| 3 | even asphere | -10.96359 | 0.05 | air |  |
| 4 | even asphere | 1.88189 | 0.30999 | 1.63491 / 23.98 | element 2 |
| 5 | even asphere | 1.53779 | 0.08692 | air |  |
| 6 | even asphere | 1.79756 | 0.3 | 1.63915 / 23.52 | element 3 |
| 7 | even asphere | 1.10464 | 0.54671 | air |  |
| 8 | even asphere | 3.664 | 0.62402 | 1.56717 / 37.4 | element 4 |
| 9 | even asphere | -151.6628 | 0.5 | air |  |
| 10 | sphere | infinity | 1.25 | air |  |
| 11 | sphere | infinity | -1.25 | mirror | element 5 |
| 12 | sphere | infinity | -0.4 | air |  |
| 13 | sphere | infinity | -2.2 | 1.5168 / 64.17 | prism |
| 14 | sphere | infinity | 2 | mirror | element 6 |
| 15 | sphere | infinity | -1 | mirror | element 7 |
| 16 | sphere | infinity | 0 | air |  |
| 17 | sphere | infinity | 0 | air |  |
| 18 | sphere | infinity | -0.31078 | air | to the image |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 3.54569 | 1.10535E-02 | -2.37619E-02 | 5.51038E-02 | -7.31852E-02 | 5.71269E-02 | -2.70837E-02 | 7.67817E-03 | -1.2004E-03 | 7.9741E-05 |
| 3 | -88.175 | 3.75683E-02 | 6.0063E-02 | -1.72126E-01 | 1.93129E-01 | -1.21215E-01 | 4.55352E-02 | -1.01392E-02 | 1.22357E-03 | -6.04962E-05 |
| 4 | -1.11753 | -6.77231E-02 | 3.05337E-01 | -6.18872E-01 | 6.59582E-01 | -4.20411E-01 | 1.63641E-01 | -3.76324E-02 | 4.60537E-03 | -2.21886E-04 |
| 5 | -2.97857 | -8.04691E-02 | 6.0462E-01 | -1.59535E+00 | 2.32597E+00 | -2.06428E+00 | 1.13397E+00 | -3.75594E-01 | 6.86622E-02 | -5.31537E-03 |
| 6 | -4.28944 | -1.20176E-02 | 1.11064E-01 | -5.07951E-01 | 1.047E+00 | -1.14248E+00 | 7.21138E-01 | -2.65043E-01 | 5.2741E-02 | -4.39872E-03 |
| 7 | -0.617228 | -9.32545E-02 | -2.50681E-01 | 6.81713E-01 | -9.18078E-01 | 7.54505E-01 | -3.83446E-01 | 1.14335E-01 | -1.76176E-02 | 9.87459E-04 |
| 8 | -13.3453 | 6.15451E-02 | -5.88048E-02 | 6.94644E-02 | -5.28833E-02 | 1.4176E-02 | 1.25406E-02 | -1.25307E-02 | 4.175E-03 | -4.95931E-04 |
| 9 | 99 | 1.80431E-02 | -4.917E-03 | -1.15032E-02 | 4.47342E-02 | -6.6736E-02 | 5.43212E-02 | -2.48871E-02 | 5.96954E-03 | -5.77902E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.68 | mm | 0.0387 | printed | lens table of Example 5 in text.md |
| f_e1 | focal length of element 1 |  | 6.322 | mm | 0.063 | printed | table 14 |
| f_e2 | focal length of element 2 |  | -20.242 | mm | 0.202 | printed | table 14 |
| f_e3 | focal length of element 3 |  | -5.347 | mm | 0.053 | printed | table 14 |
| f_e4 | focal length of element 4 |  | 6.277 | mm | 0.063 | printed | table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints -0.0145 mm in the image row: a last small shift of the image plane. It is
  included in the last distance.
- The light path is folded by a prism with one reflection and then by a second prism with two. The
  surfaces are listed as printed; after an odd number of reflections the distances are negative. The
  patent prints the indices there with a minus sign.
- The table gives no glass for the first prism (surfaces 10 to 12). It is entered as air here
- The table was read by an AI from the text of the patent and traced before it was taken.
