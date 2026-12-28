# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US11947188B2/embodiment-2
- source: US11947188B2
- example: Embodiment 2, tables 4, 5, 6
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens
including eight lenses of −+++−−+− or −−++−++− refractive powers". It has 8 elements with 2 freeform
surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal length is 1.8 mm at f/1.8,
with a half field of 60 degrees toward the corner of the image. The free form corrects the
distortion of the rectangular image, so x, y and the diagonal are different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 1.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.295), (53.555, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.708 | 0.549 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | 8.519 | 0.755 | air | R2 in the patent |
| 3 | even asphere | 2.075 | 0.307 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 2.742 | 0.405 | air | R4 in the patent |
| 5 | sphere | infinity | -0.064 | air | S1 in the patent, stop |
| 6 | even asphere | 2.674 | 0.481 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -14.782 | 0.092 | air | R6 in the patent |
| 8 | even asphere | 32.38 | 0.498 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.806 | 0.111 | air | R8 in the patent |
| 10 | even asphere | -15.506 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 4.75 | 0.159 | air | R10 in the patent |
| 12 | even asphere | -4.022 | 0.562 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 8.106 | 0.057 | air | R12 in the patent |
| 14 | even asphere | 3.198 | 0.529 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.024 | 0.04 | air | R14 in the patent |
| 16 | even asphere | 1.739 | 0.46 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | even asphere | 0.677 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.21 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.54686 | 6.8367E-02 | 1.9921E-01 | -1.0596E+00 | 3.9911E+00 | -8.4417E+00 | 1.0287E+01 | -6.6815E+00 |
| 4 | 8.0542 | 1.1476E-01 | -1.5095E-01 | 1.3534E+00 | -3.9113E+00 | 6.2604E+00 | -4.1143E+00 | 0 |
| 6 | -2.5438 | 3.8405E-02 | 4.5697E-02 | -1.6270E-01 | 3.7296E-01 | -3.5807E-01 | 0 | 0 |
| 7 | 10 | -1.6509E-01 | -1.4267E-01 | 5.5494E-01 | -1.2438E+00 | 2.1145E+00 | -1.3901E+00 | 0 |
| 8 | -9.8626 | -1.4387E-01 | -1.7571E-01 | 8.8091E-02 | 4.0660E-01 | -7.2542E-01 | 9.9246E-01 | -5.3678E-01 |
| 9 | 1.0388 | -5.3709E-02 | -3.6186E-01 | 1.3007E+00 | -3.4666E+00 | 6.2594E+00 | -6.6599E+00 | 3.6102E+00 |
| 10 | 0.9678 | -2.9049E-01 | -4.4766E-01 | 1.4371E+00 | -3.2382E+00 | 5.3054E+00 | -5.1622E+00 | 2.3585E+00 |
| 11 | -9.6609 | -1.4725E-01 | -2.3459E-01 | 8.1219E-01 | -1.5029E+00 | 1.8592E+00 | -1.3296E+00 | 4.8952E-01 |
| 12 | -3.0817 | -5.1779E-02 | 2.5053E-02 | 2.1510E-01 | -9.4059E-01 | 1.6143E+00 | -1.3190E+00 | 5.2327E-01 |
| 13 | -6.6067 | -2.2552E-02 | -1.3243E+00 | 2.4289E+00 | -2.1556E+00 | 7.8899E-01 | 3.1995E-01 | -4.8208E-01 |
| 14 | 2.2544 | 3.7333E-01 | -1.2376E+00 | 2.0616E+00 | -2.1465E+00 | 1.3193E+00 | -4.4324E-01 | 5.9492E-02 |
| 15 | -0.68946 | 7.4646E-01 | -6.3616E-01 | 8.6093E-01 | -1.1582E+00 | 9.5741E-01 | -4.7141E-01 | 1.3721E-01 |
| 16 | -1.4139 | -2.2231E-01 | -2.9057E-01 | 6.4622E-01 | -5.2936E-01 | 2.1539E-01 | -3.8740E-02 | -5.6350E-04 |
| 17 | -3.5981 | -1.8941E-01 | 1.2422E-01 | -5.2789E-02 | 1.2851E-02 | -1.2709E-03 | -1.5921E-04 | 6.1581E-05 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 1.7331E+00 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -6.4328E-01 | 0 |
| 10 | -2.9030E-01 | 0 |
| 11 | -7.1981E-02 | 0 |
| 12 | -8.1940E-02 | 0 |
| 13 | 2.0090E-01 | -2.9985E-02 |
| 14 | 4.6297E-03 | -1.5321E-03 |
| 15 | -2.1883E-02 | 1.4798E-03 |
| 16 | 1.1894E-03 | -1.1921E-04 |
| 17 | -6.9176E-06 | 2.8563E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -25 | 3.3744 |
| x^4 y^0 | 8.8397E-02 | 2.5840E-01 |
| x^2 y^2 | 1.7705E-01 | 5.1797E-01 |
| x^0 y^4 | 8.8399E-02 | 2.5866E-01 |
| x^6 y^0 | -4.8526E-02 | -1.9175E-01 |
| x^4 y^2 | -1.4577E-01 | -5.7620E-01 |
| x^2 y^4 | -1.4573E-01 | -5.7813E-01 |
| x^0 y^6 | -4.8528E-02 | -1.9223E-01 |
| x^8 y^0 | 2.2468E-02 | 1.7091E-01 |
| x^6 y^2 | 8.9912E-02 | 6.8344E-01 |
| x^4 y^4 | 1.3488E-01 | 1.0254E+00 |
| x^2 y^6 | 8.9896E-02 | 6.8734E-01 |
| x^0 y^8 | 2.2470E-02 | 1.7112E-01 |
| x^10 y^0 | -7.7307E-03 | -1.0120E-01 |
| x^8 y^2 | -3.8656E-02 | -5.0747E-01 |
| x^6 y^4 | -7.7303E-02 | -1.0095E+00 |
| x^4 y^6 | -7.7311E-02 | -1.0117E+00 |
| x^2 y^8 | -3.8653E-02 | -5.0684E-01 |
| x^0 y^10 | -7.7311E-03 | -1.0119E-01 |
| x^12 y^0 | 1.8904E-03 | 3.7792E-02 |
| x^10 y^2 | 1.1342E-02 | 2.2915E-01 |
| x^8 y^4 | 2.8354E-02 | 5.6952E-01 |
| x^6 y^6 | 3.7801E-02 | 7.5489E-01 |
| x^4 y^8 | 2.8355E-02 | 5.6655E-01 |
| x^2 y^10 | 1.1341E-02 | 2.2479E-01 |
| x^0 y^12 | 1.8901E-03 | 3.7890E-02 |
| x^14 y^0 | -3.1562E-04 | -6.2509E-03 |
| x^12 y^2 | -2.2094E-03 | -4.4619E-02 |
| x^10 y^4 | -6.6282E-03 | -1.3344E-01 |
| x^8 y^6 | -1.1048E-02 | -2.2036E-01 |
| x^6 y^8 | -1.1047E-02 | -2.1956E-01 |
| x^4 y^10 | -6.6279E-03 | -1.3074E-01 |
| x^2 y^12 | -2.2097E-03 | -4.2709E-02 |
| x^0 y^14 | -3.1558E-04 | -6.3187E-03 |
| x^16 y^0 | 3.4032E-05 | 0 |
| x^14 y^2 | 2.7228E-04 | 0 |
| x^12 y^4 | 9.5296E-04 | 0 |
| x^10 y^6 | 1.9060E-03 | 0 |
| x^8 y^8 | 2.3825E-03 | 0 |
| x^6 y^10 | 1.9062E-03 | 0 |
| x^4 y^12 | 9.5277E-04 | 0 |
| x^2 y^14 | 2.7244E-04 | 0 |
| x^0 y^16 | 3.4060E-05 | 0 |
| x^18 y^0 | -2.1295E-06 | 0 |
| x^16 y^2 | -1.9163E-05 | 0 |
| x^14 y^4 | -7.6657E-05 | 0 |
| x^12 y^6 | -1.7881E-04 | 0 |
| x^10 y^8 | -2.6828E-04 | 0 |
| x^8 y^10 | -2.6812E-04 | 0 |
| x^6 y^12 | -1.7890E-04 | 0 |
| x^4 y^14 | -7.6609E-05 | 0 |
| x^2 y^16 | -1.9127E-05 | 0 |
| x^0 y^18 | -2.1342E-06 | 0 |
| x^20 y^0 | 5.8757E-08 | 0 |
| x^18 y^2 | 5.8721E-07 | 0 |
| x^16 y^4 | 2.6350E-06 | 0 |
| x^14 y^6 | 7.0704E-06 | 0 |
| x^12 y^8 | 1.2278E-05 | 0 |
| x^10 y^10 | 1.4759E-05 | 0 |
| x^8 y^12 | 1.2405E-05 | 0 |
| x^6 y^14 | 6.9560E-06 | 0 |
| x^4 y^16 | 2.6573E-06 | 0 |
| x^2 y^18 | 5.7570E-07 | 0 |
| x^0 y^20 | 5.8687E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.7 | mm | 0.051 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 10.8 | mm | 0.0864 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.19 | mm | 0.0335 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.15 | mm | 0.0252 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.27 | mm | 0.0422 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -4.84 | mm | 0.0387 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.49 | mm | 0.0119 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.19 | mm | 0.0175 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.295) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.555, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.201 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.201.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.064 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 10.91), `f_element5` (calculated -5.322): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
