# Wide-angle lens, 5 elements, 1.207 mm, f/2.08

- lens: US12366728B2/embodiment-2
- source: US12366728B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.207
- f_number: 2.08
- half_field_deg: 60.21
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, image
acquisition module and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.207 mm at f/2.08, with a half field of 60.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1005 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.519 | 0.309 | 1.535 / 55.751 | element 1, asphere |
| 2 | 0.734 | 0.353 | air | asphere |
| 3 | 1.011 | 0.567 | 1.671 / 19.244 | element 2, asphere |
| 4 | 1.676 | 0.252 | air | asphere |
| 5 | infinity | 0.05 | air | stop in the patent, stop |
| 6 | 2.921 | 0.833 | 1.535 / 55.751 | 5 in the patent, element 3, asphere |
| 7 | -0.947 | 0.05 | air | 6 in the patent, asphere |
| 8 | -2.258 | 0.352 | 1.661 / 20.37 | 7 in the patent, element 4, asphere |
| 9 | 19.365 | 0.388 | air | 8 in the patent, asphere |
| 10 | 0.822 | 0.799 | 1.535 / 55.751 | 9 in the patent, element 5, asphere |
| 11 | 2.145 | 0.296 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.517 / 64.167 | 11 in the patent |
| 13 | infinity | 0.36 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.35 | 1.576E-01 | -2.761E-01 | 3.044E-01 | -2.146E-01 | 1.008E-01 | -3.109E-02 | 5.958E-03 |
| 2 | -1.291 | 3.118E-01 | -9.886E-01 | 3.715E+00 | -1.732E+01 | 5.145E+01 | -8.628E+01 | 8.154E+01 |
| 3 | 0.08018 | -7.003E-02 | -1.847E-01 | 1.42E+00 | -8.196E+00 | 2.606E+01 | -3.259E+01 | -7.013E+00 |
| 4 | 6.238 | 2.076E-01 | -4.431E-02 | -8.944E-01 | 7.837E+01 | -7.277E+02 | 3.274E+03 | -7.028E+03 |
| 6 | 2.193 | 1.218E-01 | -3.23E+00 | 6.555E+01 | -8.424E+02 | 6.548E+03 | -3.134E+04 | 8.933E+04 |
| 7 | 0.2265 | -6.698E-01 | 1.121E+01 | -1.019E+02 | 5.508E+02 | -1.952E+03 | 4.516E+03 | -6.514E+03 |
| 8 | -3.534 | -1.473E+00 | 1.447E+01 | -1.066E+02 | 5.074E+02 | -1.656E+03 | 3.643E+03 | -5.161E+03 |
| 9 | -76.38 | -1.455E+00 | 6.787E+00 | -2.569E+01 | 7.093E+01 | -1.38E+02 | 1.82E+02 | -1.536E+02 |
| 10 | -3.847 | -1.693E-01 | 4.304E-01 | -8.465E-01 | 1.054E+00 | -8.652E-01 | 4.646E-01 | -1.572E-01 |
| 11 | -4.24 | -7.3E-02 | 4.602E-02 | -5.199E-02 | 2.83E-02 | -4.812E-03 | -1.871E-03 | 1.074E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -6.286E-04 | 2.677E-05 |
| 2 | -3.918E+01 | 6.893E+00 |
| 3 | 5.61E+01 | -3.892E+01 |
| 4 | 4.521E+03 | 2.797E+03 |
| 6 | -1.377E+05 | 8.714E+04 |
| 7 | 5.285E+03 | -1.833E+03 |
| 8 | 4.258E+03 | -1.546E+03 |
| 9 | 7.456E+01 | -1.576E+01 |
| 10 | 3.031E-02 | -2.522E-03 |
| 11 | -2.099E-04 | 1.584E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.207 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.45 | mm | 0.0116 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.829 | mm | 0.0226 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.445 | mm | 0.0116 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.041 | mm | 0.0243 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.058 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
