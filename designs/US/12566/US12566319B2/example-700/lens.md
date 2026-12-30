# Miniature camera lens, 6 elements, 8.78 mm, f/1.4

- lens: US12566319B2/example-700
- source: US12566319B2
- example: Example 700, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.78
- f_number: 1.4
- half_field_deg: 38.33
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out wide-angle lenses for telephones.
It has 6 elements and 12 aspheric surfaces. The focal length is 8.78 mm at f/1.4, with a half field
of 38.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.062 | 0.97 | 1.661 / 20.373 | element 1, asphere |
| 2 | 3.354 | 0.625 | air | asphere |
| 3 | 4.987 | 0.472 | 1.636 / 23.972 | element 2, asphere |
| 4 | 44.027 | 0.012 | air | asphere |
| 5 | 7.765 | 0.349 | 1.681 / 18.154 | element 3, asphere |
| 6 | 3.409 | 0.209 | air | asphere |
| 7 | 11.586 | 1.936 | 1.545 / 55.987 | element 4, asphere |
| 8 | -8.331 | 0.324 | air | asphere |
| 9 | -3.242 | 0.704 | 1.671 / 19.243 | element 5, asphere |
| 10 | -3.676 | 0.01 | air | asphere |
| 11 | 4.098 | 1.639 | 1.671 / 19.243 | element 6, asphere |
| 12 | 4.256 | 4.767 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 | filter |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.60206714479E-03 | -2.019794329744E-03 | 3.946975505222E-04 | -5.771838984686E-05 | 5.686725769992E-06 | -4.6786106466E-07 | 2.645679022006E-08 | -6.370750849995E-10 |
| 2 | 0 | 2.20826966209E-03 | -1.791504063449E-03 | -5.941312494357E-04 | 3.238435084212E-04 | -6.71834977277E-05 | 6.726160020798E-06 | -3.165338496096E-07 | 5.302726038145E-09 |
| 3 | 0 | -1.960245259589E-03 | 9.891369622832E-03 | -5.425874964026E-03 | 1.350293588015E-03 | -2.115658527959E-04 | 2.10147467816E-05 | -1.17638360911E-06 | 2.779534340186E-08 |
| 4 | 0 | 4.933454967123E-02 | -1.203650977892E-02 | 1.140720458301E-03 | -1.126173307609E-04 | 2.975317754917E-05 | -4.698585924888E-06 | 3.271105677869E-07 | -8.360314691354E-09 |
| 5 | 0 | 5.689568976465E-02 | -4.23202196457E-02 | 1.506779751087E-02 | -3.293734908177E-03 | 4.683370677141E-04 | -4.203754455287E-05 | 2.134536641986E-06 | -4.623505644137E-08 |
| 6 | 0 | 2.396278381348E-02 | -3.0114389956E-02 | 1.106017589336E-02 | -2.332107840175E-03 | 3.076851273764E-04 | -2.517864389207E-05 | 1.168484597715E-06 | -2.365064467654E-08 |
| 7 | 0 | 2.227774101287E-02 | -6.383307678401E-03 | -9.850957197886E-05 | 4.42839322752E-04 | -1.000497577171E-04 | 1.023148588153E-05 | -5.156185919703E-07 | 1.045587714995E-08 |
| 8 | 0 | -1.740654475468E-02 | 5.857194661993E-03 | -7.993448909866E-04 | 1.75923002931E-06 | 1.719608785781E-05 | -2.498547822028E-06 | 1.428585397419E-07 | -2.788710206133E-09 |
| 9 | 0 | 6.76346475377E-04 | 9.616692316001E-03 | -3.573667103045E-03 | 7.985901130782E-04 | -1.155786010511E-04 | 1.122374780434E-05 | -6.568171478464E-07 | 1.715137375333E-08 |
| 10 | 0 | 1.119937831423E-02 | 1.290107305776E-03 | -8.275491409666E-04 | 1.727289231555E-04 | -1.499829871253E-05 | 1.299502955964E-07 | 8.16576772141E-08 | -4.631043619376E-09 |
| 11 | 0 | -5.10745681433E-03 | -1.128048039188E-03 | 2.975570337217E-04 | -4.648013821918E-05 | 4.858865231137E-06 | -3.22640045454E-07 | 1.206623524304E-08 | -1.972221111945E-10 |
| 12 | 0 | -6.307127813916E-03 | 5.365821711417E-04 | -1.493262518953E-04 | 2.250167429062E-05 | -1.90203641976E-06 | 8.883773709845E-08 | -2.046237672033E-09 | 1.317014028035E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.78 | mm | 0.132 | printed | lens table of Example 700 in text.md |
| f_e1 | focal length of element 1 |  | -63.86 | mm | 5.098 | printed | lens table of Example 700 in text.md |
| f_e2 | focal length of element 2 |  | 8.74 | mm | 0.437 | printed | lens table of Example 700 in text.md |
| f_e3 | focal length of element 3 |  | -9.13 | mm | 0.457 | printed | lens table of Example 700 in text.md |
| f_e4 | focal length of element 4 |  | 9.19 | mm | 0.46 | printed | lens table of Example 700 in text.md |
| f_e5 | focal length of element 5 |  | -117.87 | mm | 17.367 | printed | lens table of Example 700 in text.md |
| f_e6 | focal length of element 6 |  | 31.38 | mm | 1.569 | printed | lens table of Example 700 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- The table was read by an AI from the text of the patent and traced before it was taken.
