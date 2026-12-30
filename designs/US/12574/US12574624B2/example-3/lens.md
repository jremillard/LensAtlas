# Telephoto lens, 7 elements, 9.75 mm, f/3.533

- lens: US12574624B2/example-3
- source: US12574624B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.75
- f_number: 3.533
- half_field_deg: 13.005
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Samsung Electronics from a patent on folded telephoto lenses for telephones. It
has 7 elements and 8 aspheric surfaces. The focal length is 9.75 mm at f/3.533, with a half field of
13.005 degrees.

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
- Half field: 13.005 degrees.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | even asphere | 2.77006 | 0.86599 | 1.56717 / 37.4 | element 1 |
| 3 | even asphere | -12.0379 | 0.0616 | air |  |
| 4 | even asphere | 2.88557 | 0.37205 | 1.65035 / 21.53 | element 2 |
| 5 | even asphere | 1.62093 | 0.43149 | air |  |
| 6 | even asphere | -3.83961 | 0.40769 | 1.65035 / 21.53 | element 3 |
| 7 | even asphere | -1.58818 | 0.11118 | air |  |
| 8 | even asphere | -2.94631 | 0.35 | 1.67074 / 19.24 | element 4 |
| 9 | even asphere | 9.24009 | 0.7 | air |  |
| 10 | sphere | infinity | 1.25 | 1.94593 / 17.98 | prism |
| 11 | sphere | infinity | -1.25 | mirror | element 5 |
| 12 | sphere | infinity | -0.4 | air |  |
| 13 | sphere | infinity | -2.2 | 1.5168 / 64.17 | prism |
| 14 | sphere | infinity | 2 | mirror | element 6 |
| 15 | sphere | infinity | -1 | mirror | element 7 |
| 16 | sphere | infinity | 0 | air |  |
| 17 | sphere | infinity | 0 | air |  |
| 18 | sphere | infinity | -0.4994 | air | to the image |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.0810478 | 3.89242E-03 | 2.12816E-03 | -2.36071E-02 | 5.43328E-02 | -6.93422E-02 | 5.39312E-02 | -2.52394E-02 | 6.50235E-03 | -7.06822E-04 |
| 3 | -10.7329 | -1.22249E-03 | 7.89209E-02 | -2.30898E-01 | 3.80458E-01 | -3.95273E-01 | 2.6923E-01 | -1.18898E-01 | 3.1083E-02 | -3.63698E-03 |
| 4 | -35.2748 | 6.63243E-02 | -1.44481E-01 | 3.8672E-01 | -8.75872E-01 | 1.24937E+00 | -1.0611E+00 | 5.12826E-01 | -1.27018E-01 | 1.19052E-02 |
| 5 | -12.3794 | 1.58664E-01 | -4.40392E-01 | 1.44789E+00 | -3.49196E+00 | 5.11237E+00 | -4.32867E+00 | 1.90746E+00 | -3.12209E-01 | -1.48722E-02 |
| 6 | -18.4495 | -1.69007E-01 | 3.19143E-01 | 5.07715E-01 | -3.29326E+00 | 6.64886E+00 | -7.13404E+00 | 4.25874E+00 | -1.30636E+00 | 1.553E-01 |
| 7 | 0.0392612 | 1.11348E-01 | 2.47133E-01 | 1.51521E-01 | -2.83173E+00 | 7.24173E+00 | -9.33951E+00 | 6.79319E+00 | -2.65449E+00 | 4.34723E-01 |
| 8 | -63.9361 | -1.13976E-01 | 8.97714E-01 | -2.78258E+00 | 4.75363E+00 | -4.98512E+00 | 3.1041E+00 | -9.67449E-01 | 4.06789E-02 | 3.73469E-02 |
| 9 | 55.805 | 2.54008E-02 | -9.51414E-02 | 1.17247E-01 | -2.00145E-01 | 3.37174E-01 | -4.00681E-01 | 2.92626E-01 | -1.18844E-01 | 2.05172E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.75 | mm | 0.039 | printed | lens table of Example 3 in text.md |
| f_e1 | focal length of element 1 |  | 4.031 | mm | 0.04 | printed | table 8 |
| f_e2 | focal length of element 2 |  | -6.369 | mm | 0.064 | printed | table 8 |
| f_e3 | focal length of element 3 |  | 3.844 | mm | 0.038 | printed | table 8 |
| f_e4 | focal length of element 4 |  | -3.253 | mm | 0.033 | printed | table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints -0.0115 mm in the image row: a last small shift of the image plane. It is
  included in the last distance.
- The light path is folded by a prism with one reflection and then by a second prism with two. The
  surfaces are listed as printed; after an odd number of reflections the distances are negative. The
  patent prints the indices there with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
