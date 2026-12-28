# Miniature camera lens with freeform surfaces, 5 elements, 5.827 mm, f/2.4

- lens: US11747592B2/embodiment-1
- source: US11747592B2
- example: Embodiment 1, tables 1, 2, 3
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.827
- f_number: 2.4
- half_field_deg: 22.765
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 5.827 mm at f/2.4, with a half field of 22.765 degrees toward the corner of the
image. The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.428.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.29), (18.65, 0), (18.5576, 14.1325).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.433 | air | S1 in the patent, stop |
| 2 | even asphere | 1.811 | 0.935 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 3 | even asphere | -11.93 | 0.341 | air | R2 in the patent |
| 4 | even asphere | -5.941 | 0.249 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 3.129 | 0.497 | air | R4 in the patent |
| 6 | even asphere | 6.702 | 0.485 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -13.472 | 0.833 | air | R6 in the patent |
| 8 | even asphere | 6.218 | 0.371 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | 3.7 | 0.827 | air | R8 in the patent |
| 10 | XY polynomial | -3.831 | 0.587 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | XY polynomial | -19.293 | 0.238 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.204 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0082132 | -1.9036E-03 | 2.8968E-03 | -4.7666E-03 | 4.7195E-03 | -1.2770E-03 | -5.2540E-04 | 2.1370E-04 |
| 3 | 89.003 | 3.6335E-02 | -6.5660E-03 | 9.4637E-03 | -3.4330E-03 | -2.0327E-03 | -9.0168E-04 | 1.5627E-03 |
| 4 | 23.323 | 7.6515E-02 | 8.6384E-03 | -2.5759E-02 | -2.5989E-03 | 9.2874E-03 | 1.8049E-03 | 4.3216E-04 |
| 5 | 3.8433 | 9.1345E-03 | 7.5192E-02 | -6.3858E-02 | -5.0771E-03 | 2.2625E-02 | 6.7339E-03 | -5.5010E-03 |
| 6 | -119.9 | -3.7757E-02 | 2.6953E-02 | 7.5510E-03 | 3.9620E-03 | -5.4690E-03 | -2.1947E-03 | 2.0721E-03 |
| 7 | 73.124 | -8.1933E-02 | 5.5401E-02 | -1.3958E-02 | 3.6908E-03 | 2.6274E-03 | -2.3573E-03 | 9.4801E-04 |
| 8 | 15.821 | -1.8148E-01 | 2.0492E-02 | 6.5868E-03 | -5.3405E-03 | 3.9722E-03 | -1.9211E-03 | 2.1227E-04 |
| 9 | 2.4639 | -1.2467E-01 | 2.5568E-02 | 1.6938E-03 | -7.6584E-04 | -6.2533E-04 | 2.4305E-04 | -5.3408E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 6.5934E-05 | -2.9382E-05 |
| 3 | 9.4614E-04 | -6.2180E-04 |
| 4 | -7.6675E-04 | -3.0976E-04 |
| 5 | -1.7612E-03 | -3.2635E-04 |
| 6 | 1.0069E-03 | -8.1127E-04 |
| 7 | -2.9722E-04 | -6.5043E-05 |
| 8 | -7.5659E-05 | 8.4177E-06 |
| 9 | 2.1061E-05 | -4.1501E-06 |

| term | surface 10 | surface 11 |
|---|---|---|
| K | 0.20826 | -940.88 |
| x^4 y^0 | -8.8409E-04 | -5.0313E-02 |
| x^2 y^2 | -1.6015E-03 | -1.0154E-01 |
| x^0 y^4 | -1.0831E-04 | -4.9262E-02 |
| x^6 y^0 | 7.5852E-03 | 1.4544E-02 |
| x^4 y^2 | 2.2487E-02 | 4.3827E-02 |
| x^2 y^4 | 2.2669E-02 | 4.3993E-02 |
| x^0 y^6 | 8.2847E-03 | 1.5281E-02 |
| x^8 y^0 | -1.5723E-03 | -2.5487E-03 |
| x^6 y^2 | -6.3340E-03 | -1.0160E-02 |
| x^4 y^4 | -9.4945E-03 | -1.5236E-02 |
| x^2 y^6 | -6.2101E-03 | -1.0083E-02 |
| x^0 y^8 | -1.5977E-03 | -2.5024E-03 |
| x^10 y^0 | -1.9141E-04 | 7.0175E-05 |
| x^8 y^2 | -9.7378E-04 | 3.4837E-04 |
| x^6 y^4 | -1.9550E-03 | 6.9710E-04 |
| x^4 y^6 | -1.9288E-03 | 7.0389E-04 |
| x^2 y^8 | -9.2042E-04 | 3.6964E-04 |
| x^0 y^10 | -2.2035E-04 | 6.7642E-05 |
| x^12 y^0 | 6.2266E-05 | 6.6405E-06 |
| x^10 y^2 | 3.6805E-04 | 3.0687E-05 |
| x^8 y^4 | 9.1609E-04 | 7.5628E-05 |
| x^6 y^6 | 1.2279E-03 | 1.0191E-04 |
| x^4 y^8 | 9.2946E-04 | 7.9289E-05 |
| x^2 y^10 | 5.3210E-04 | 4.5277E-05 |
| x^0 y^12 | 5.6911E-05 | 4.6070E-06 |
| x^14 y^0 | 1.9260E-05 | -9.9328E-07 |
| x^12 y^2 | 1.3284E-04 | -1.1458E-05 |
| x^10 y^4 | 3.9602E-04 | -3.4304E-05 |
| x^8 y^6 | 6.6229E-04 | -5.9316E-05 |
| x^6 y^8 | 6.6434E-04 | -5.7549E-05 |
| x^4 y^10 | 4.0229E-04 | -2.9590E-05 |
| x^2 y^12 | 2.0834E-04 | -5.3515E-06 |
| x^0 y^14 | 1.7861E-05 | -1.9258E-06 |
| x^16 y^0 | -4.1821E-06 | 1.0027E-06 |
| x^14 y^2 | -3.3861E-05 | 7.3681E-06 |
| x^12 y^4 | -1.2006E-04 | 2.5741E-05 |
| x^10 y^6 | -2.3939E-04 | 5.0713E-05 |
| x^8 y^8 | -2.9836E-04 | 6.3535E-05 |
| x^6 y^10 | -2.3845E-04 | 5.2355E-05 |
| x^4 y^12 | -1.1854E-04 | 2.7464E-05 |
| x^2 y^14 | -2.7657E-05 | 9.3778E-06 |
| x^0 y^16 | -4.6027E-06 | 8.7221E-07 |
| x^18 y^0 | 5.3820E-07 | 1.1186E-08 |
| x^16 y^2 | 4.9028E-06 | 1.2334E-07 |
| x^14 y^4 | 1.8801E-05 | 5.5888E-07 |
| x^12 y^6 | 4.4063E-05 | 1.0544E-06 |
| x^10 y^8 | 6.6611E-05 | 1.4477E-06 |
| x^8 y^10 | 6.6388E-05 | 1.8229E-06 |
| x^6 y^12 | 4.3448E-05 | 1.9797E-06 |
| x^4 y^14 | 1.5377E-05 | 1.9014E-06 |
| x^2 y^16 | 1.9781E-06 | 1.3417E-06 |
| x^0 y^18 | 4.5900E-07 | 1.1247E-08 |
| x^20 y^0 | -9.6944E-08 | -2.2250E-08 |
| x^18 y^2 | -8.5129E-07 | -1.0735E-07 |
| x^16 y^4 | -4.2386E-06 | -4.2696E-07 |
| x^14 y^6 | -1.1261E-05 | -1.2304E-06 |
| x^12 y^8 | -1.9459E-05 | -2.2659E-06 |
| x^10 y^10 | -2.3407E-05 | -2.6148E-06 |
| x^8 y^12 | -1.9779E-05 | -1.8045E-06 |
| x^6 y^14 | -1.2097E-05 | 1.4668E-06 |
| x^4 y^16 | -7.3150E-06 | -1.1929E-06 |
| x^2 y^18 | 1.8017E-06 | 1.2556E-06 |
| x^0 y^20 | -2.5326E-08 | -1.5751E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.827 | mm | 0.0233 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 2.947 | mm | 0.0236 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -3.032 | mm | 0.0243 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 6.759 | mm | 0.0541 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -17.628 | mm | 0.141 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.861 | mm | 0.0709 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 14.29) deg | 1.5 | mm | 0.03 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (18.65, 0) deg | 2 | mm | 0.04 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (18.5576, 14.1325) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.777 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.777.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.433 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -3.067), `f_element3` (calculated 6.836): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
