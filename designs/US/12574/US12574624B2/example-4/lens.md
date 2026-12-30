# Telephoto lens, 7 elements, 9.68 mm, f/2.881

- lens: US12574624B2/example-4
- source: US12574624B2
- example: Example 4, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.68
- f_number: 2.881
- half_field_deg: 13.145
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Samsung Electronics from a patent on folded telephoto lenses for telephones. It
has 7 elements and 8 aspheric surfaces. The focal length is 9.68 mm at f/2.881, with a half field of
13.145 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.145 degrees.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | even asphere | 10.23859 | 0.69844 | 1.56717 / 37.4 | element 1 |
| 3 | even asphere | -3.67904 | 0.03 | air |  |
| 4 | even asphere | 2.44406 | 0.55983 | 1.67074 / 19.24 | element 2 |
| 5 | even asphere | 1.42049 | 0.54467 | air |  |
| 6 | even asphere | -4.25861 | 0.49706 | 1.63491 / 23.98 | element 3 |
| 7 | even asphere | -1.66696 | 0.03 | air |  |
| 8 | even asphere | -1.76751 | 0.3 | 1.67074 / 19.24 | element 4 |
| 9 | even asphere | -4.13991 | 0.70654 | air |  |
| 10 | sphere | infinity | 1.25 | air |  |
| 11 | sphere | infinity | -1.25 | mirror | element 5 |
| 12 | sphere | infinity | -0.4 | air |  |
| 13 | sphere | infinity | -2.112 | 1.5168 / 64.17 | prism |
| 14 | sphere | infinity | 1.92 | mirror | element 6 |
| 15 | sphere | infinity | -0.96 | mirror | element 7 |
| 16 | sphere | infinity | 0 | air |  |
| 17 | sphere | infinity | -0.50348 | air | to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 4.81667 | -5.69341E-03 | 1.09285E-02 | -1.42841E-02 | 8.19285E-03 | -2.45082E-03 | 3.86474E-04 | -2.11244E-05 | 0 | 0 |
| 3 | -7.6718 | -1.41529E-02 | 3.11212E-02 | -3.52427E-02 | 2.12171E-02 | -6.70839E-03 | 1.03371E-03 | -4.89217E-05 | 0 | 0 |
| 4 | -12.793 | 6.40785E-02 | -1.45066E-01 | 1.78679E-01 | -1.58613E-01 | 9.69236E-02 | -3.74055E-02 | 8.10136E-03 | -7.44946E-04 | 0 |
| 5 | -3.65531 | 1.03174E-01 | -3.28039E-01 | 5.34709E-01 | -5.65257E-01 | 3.91252E-01 | -1.71139E-01 | 4.31012E-02 | -4.76448E-03 | 0 |
| 6 | -35.4859 | 9.73396E-02 | -3.06865E-01 | 5.45067E-01 | -5.16128E-01 | 2.71914E-01 | -7.4266E-02 | 8.14168E-03 | 0 | 0 |
| 7 | 0.0107597 | 4.31057E-01 | -3.53551E-01 | -1.27186E+00 | 4.85328E+00 | -7.23925E+00 | 5.844E+00 | -2.67247E+00 | 6.51585E-01 | -6.58923E-02 |
| 8 | -11.4768 | 6.76674E-02 | 4.28382E-01 | -2.8351E+00 | 7.0972E+00 | -9.5085E+00 | 7.40401E+00 | -3.35737E+00 | 8.22811E-01 | -8.4302E-02 |
| 9 | -1.62287 | -1.20789E-02 | 2.74527E-01 | -8.86537E-01 | 1.64961E+00 | -1.88424E+00 | 1.33871E+00 | -5.74932E-01 | 1.36345E-01 | -1.36861E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.68 | mm | 0.0387 | printed | lens table of Example 4 in text.md |
| f_e1 | focal length of element 1 |  | 4.83 | mm | 0.048 | printed | table 11 |
| f_e2 | focal length of element 2 |  | -6.415 | mm | 0.064 | printed | table 11 |
| f_e3 | focal length of element 3 |  | 3.975 | mm | 0.04 | printed | table 11 |
| f_e4 | focal length of element 4 |  | -4.788 | mm | 0.048 | printed | table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 0.0121 mm in the image row: a last small shift of the image plane. It is included
  in the last distance.
- The light path is folded by a prism with one reflection and then by a second prism with two. The
  surfaces are listed as printed; after an odd number of reflections the distances are negative. The
  patent prints the indices there with a minus sign.
- The table gives no glass for the first prism (surfaces 10 to 12). It is entered as air here
- The table was read by an AI from the text of the patent and traced before it was taken.
