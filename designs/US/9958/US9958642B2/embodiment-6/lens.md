# Miniature camera lens, 4 elements, 1.043 mm, f/2

- lens: US9958642B2/embodiment-6
- source: US9958642B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.043
- f_number: 2
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.043 mm at
f/2, with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0001 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.012 | air | stop |
| 2 | 1.000446988 | 0.186 | 1.545 / 55.96 | element 1, asphere |
| 3 | -6.0357696 | -0.1 | air | asphere |
| 4 | infinity | 0.176 | air |  |
| 5 | -4.337545744 | 0.17 | 1.642 / 22.46 | element 2, asphere |
| 6 | -28916.23724 | 0.079 | air | asphere |
| 7 | -0.651972381 | 0.266 | 1.545 / 55.96 | element 3, asphere |
| 8 | -0.497406556 | 0.02 | air | asphere |
| 9 | 0.362732663 | 0.177 | 1.642 / 22.46 | element 4, asphere |
| 10 | 0.304676592 | 0.216 | air | asphere |
| 11 | infinity | 0.2 | 1.517 / 64.13 |  |
| 12 | infinity | 0.26 | air |  |
| 13 | infinity | -0.005283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -90 | 1.310232E+01 | -7.444401E+02 | 3.707345E+04 | -1.429154E+06 | 3.81272E+07 | -6.712446E+08 | 7.382635E+09 |
| 3 | 0.9483066 | -4.764985E+00 | 2.21986E+01 | -1.58625E+03 | 3.034595E+04 | -2.946738E+05 | 1.471009E+06 | -3.259289E+06 |
| 5 | 0.3225514 | -4.212068E+00 | -8.986938E+01 | 3.949905E+03 | -1.685039E+05 | 4.146685E+06 | -5.700304E+07 | 4.475375E+08 |
| 6 | 14.41165 | 5.826507E+00 | -1.770184E+02 | 3.421422E+03 | -5.616148E+04 | 6.427338E+05 | -4.735831E+06 | 2.129845E+07 |
| 7 | -44.47187 | -5.513197E-01 | 1.756014E+02 | -3.162749E+03 | 2.463516E+04 | -6.044917E+04 | -4.318123E+05 | 3.775033E+06 |
| 8 | -1.001136 | 2.309595E+00 | -6.82475E+01 | 2.141488E+03 | -3.013814E+04 | 2.452718E+05 | -1.228633E+06 | 3.721181E+06 |
| 9 | -2.632225 | -3.720217E+00 | 4.865481E+01 | -4.534249E+02 | 2.505701E+03 | -9.184997E+03 | 2.420553E+04 | -4.71445E+04 |
| 10 | -3.271975 | -3.619313E-01 | 3.087579E+00 | -7.001472E+01 | 4.578605E+02 | -1.577881E+03 | 3.198959E+03 | -3.841218E+03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -4.584926E+10 | 1.2261E+11 |
| 3 | 0 | 0 |
| 5 | -1.880301E+09 | 3.268649E+09 |
| 6 | -5.284522E+07 | 5.487006E+07 |
| 7 | -1.121592E+07 | 1.244712E+07 |
| 8 | -6.250752E+06 | 4.488617E+06 |
| 9 | 6.085866E+04 | -3.714651E+04 |
| 10 | 2.541362E+03 | -7.200315E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04309 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.586 | mm | 0.0127 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.699 | mm | 0.0536 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.388 | mm | 0.0191 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.065 | mm | 0.121 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -6.75733), `f_element4` (calculated 15.4409):
  patent's element focal length is at the 555 nm reference; the printed index 1.642 is the d-line
  value.
