# Camera lens, 6 elements, 13.476 mm, f/1.6

- lens: US10228545B2/embodiment-3
- source: US10228545B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.476
- f_number: 1.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 13.476 mm at
f/1.6, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -2.022 | air | stop |
| 2 | 5.023438231 | 2.77 | 1.565 / 58 | element 1, asphere |
| 3 | 18.82597774 | 0.05 | air | asphere |
| 4 | 5.574455274 | 1.067 | 1.565 / 58 | element 2, asphere |
| 5 | 9.624741343 | 0.096 | air | asphere |
| 6 | 9.230203988 | 0.394 | 1.661 / 20.4 | element 3, asphere |
| 7 | 3.970267553 | 1.353 | air | asphere |
| 8 | 4.28472018 | 0.362 | 1.565 / 54.5 | element 4, asphere |
| 9 | 3.692581429 | 2.278 | air | asphere |
| 10 | -3.862435713 | 0.614 | 1.661 / 20.4 | element 5, asphere |
| 11 | -3.264217886 | 0.625 | air | asphere |
| 12 | 14.48522736 | 1.486 | 1.65 / 21.4 | element 6, asphere |
| 13 | 8.713405664 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 2.204 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1804347 | 2.336907E-05 | -1.121223E-05 | 7.045784E-07 | -7.420669E-08 |
| 3 | -44.96778 | -6.746122E-04 | -3.08326E-06 | 1.128476E-06 | -2.426926E-08 |
| 4 | -0.3248381 | -1.068436E-03 | 5.815113E-06 | -2.542703E-06 | 5.466436E-07 |
| 5 | -2.698201 | -6.123438E-04 | 3.677497E-05 | 6.462691E-06 | -3.825838E-07 |
| 6 | -8.116769 | -4.06171E-04 | 2.322692E-05 | 3.773397E-06 | -1.044259E-07 |
| 7 | 0.7334189 | -1.751372E-03 | -4.669641E-05 | -2.349425E-05 | 1.191944E-06 |
| 8 | -4.115281 | -1.0228E-02 | -1.711629E-04 | 4.101813E-05 | -2.185021E-06 |
| 9 | -3.155896 | -1.073018E-02 | -9.861801E-05 | 3.298969E-05 | -2.955185E-06 |
| 10 | -0.5062143 | -1.202346E-03 | -1.936499E-04 | -3.428454E-05 | -1.734224E-06 |
| 11 | -0.3395803 | 4.813195E-03 | -1.510782E-04 | -1.534602E-05 | 2.105333E-06 |
| 12 | -21.274533 | 3.62163E-04 | 1.66184E-05 | -4.33122E-07 | -1.71745E-08 |
| 13 | -30.55616 | -1.823735E-03 | 5.133584E-05 | -4.665563E-07 | -2.484068E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.476 | mm | 0.0539 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.271 | mm | 0.0902 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.338 | mm | 0.171 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.772 | mm | 0.0862 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -60.531 | mm | 0.484 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 22.411 | mm | 0.179 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -37.15 | mm | 0.297 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 20 deg | 5 | mm | 0.1 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, refractive indices, Abbe numbers, distance to the image.
- **Doubtful values** `f_element3` (calculated -10.8641), `f_element5` (calculated 22.638): printed
  focal length is at the 555 nm reference wavelength; the table index is a d-line value.
