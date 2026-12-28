# Miniature camera lens with freeform surfaces, 5 elements, 8.85 mm, f/2.23

- lens: US11693210B2/embodiment-4
- source: US11693210B2
- example: Embodiment 4, tables 10, 11, 12
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.85
- f_number: 2.23
- half_field_deg: 14.57
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 16) and 8 even aspheres. The
focal length is 8.85 mm at f/2.23, with a half field of 14.57 degrees toward the corner of the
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
- Entrance pupil diameter 3.969.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.865), (11.745, 0), (11.7465, 8.864).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.921 | air | S1 in the patent, stop |
| 2 | XY polynomial | 2.399 | 1.846 | 1.5438 / 56.03 | R1 in the patent, element 1 |
| 3 | XY polynomial | -6.571 | 0.191 | air | R2 in the patent |
| 4 | even asphere | -10.067 | 0.277 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 4.048 | 1.091 | air | R4 in the patent |
| 6 | even asphere | -124.805 | 0.424 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -3.07 | 0.05 | air | R6 in the patent |
| 8 | even asphere | 58.824 | 0.25 | 1.5438 / 56.03 | R7 in the patent, element 4 |
| 9 | even asphere | 1.849 | 1.992 | air | R8 in the patent |
| 10 | even asphere | -9.643 | 0.64 | 1.5346 / 55.69 | R9 in the patent, element 5 |
| 11 | even asphere | -43.478 | 0.5 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.34 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 10 | -5.4364E-02 | 8.1251E-02 | -5.3330E-02 | 1.5966E-02 | 2.9352E-03 | -4.0168E-03 | 1.2242E-03 |
| 5 | 4.6335 | -5.7562E-02 | 6.8290E-02 | -4.6228E-02 | 1.2551E-02 | 6.8022E-03 | -5.8547E-03 | 1.2685E-03 |
| 6 | 10 | -1.3655E-02 | -9.8791E-03 | -1.1459E-01 | 1.6240E-01 | -1.0551E-01 | 3.3180E-02 | -3.8994E-03 |
| 7 | -8.8377 | 1.6620E-01 | -4.5501E-01 | 5.1840E-01 | -3.5898E-01 | 1.4815E-01 | -3.3946E-02 | 3.4010E-03 |
| 8 | 10 | 1.6019E-01 | -4.5249E-01 | 6.6565E-01 | -5.3832E-01 | 2.4361E-01 | -5.7274E-02 | 4.9156E-03 |
| 9 | -9.192 | 7.7133E-02 | -4.4370E-02 | 9.3970E-02 | -9.8633E-02 | 5.3146E-02 | -1.4877E-02 | 1.6897E-03 |
| 10 | 2.4349 | -4.0987E-02 | 2.2379E-02 | -1.6728E-02 | 1.0509E-02 | -4.1356E-03 | 9.5532E-04 | -1.1680E-04 |
| 11 | 7.3235 | -5.9969E-02 | 2.0176E-02 | -1.1322E-02 | 4.2685E-03 | -7.1834E-04 | -1.0564E-04 | 7.4160E-05 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -1.3063E-04 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 1.5600E-04 | 0 |
| 9 | 0 | 0 |
| 10 | 5.8568E-06 | 0 |
| 11 | -1.3631E-05 | 9.3096E-07 |

| term | surface 2 | surface 3 |
|---|---|---|
| K | -0.090691 | 9.0625 |
| x^4 y^0 | 7.2872E-05 | -8.2346E-05 |
| x^2 y^2 | 2.0010E-04 | -1.7225E-04 |
| x^0 y^4 | 7.4907E-05 | -4.6429E-05 |
| x^6 y^0 | -2.7155E-04 | 1.9843E-02 |
| x^4 y^2 | -8.8395E-04 | 5.9973E-02 |
| x^2 y^4 | -8.8442E-04 | 5.9633E-02 |
| x^0 y^6 | -2.4962E-04 | 1.9893E-02 |
| x^8 y^0 | -2.4130E-04 | -1.4885E-02 |
| x^6 y^2 | -9.0357E-04 | -5.9954E-02 |
| x^4 y^4 | -1.3286E-03 | -8.9873E-02 |
| x^2 y^6 | -9.1470E-04 | -5.9473E-02 |
| x^0 y^8 | -2.5072E-04 | -1.4948E-02 |
| x^10 y^0 | 4.5948E-04 | 7.5189E-03 |
| x^8 y^2 | 2.2916E-03 | 3.7617E-02 |
| x^6 y^4 | 4.5714E-03 | 7.5361E-02 |
| x^4 y^6 | 4.5857E-03 | 7.5176E-02 |
| x^2 y^8 | 2.2970E-03 | 3.7451E-02 |
| x^0 y^10 | 4.6231E-04 | 7.5289E-03 |
| x^12 y^0 | -2.7339E-04 | -2.5100E-03 |
| x^10 y^2 | -1.6563E-03 | -1.4930E-02 |
| x^8 y^4 | -4.1360E-03 | -3.7382E-02 |
| x^6 y^6 | -5.5329E-03 | -4.9857E-02 |
| x^4 y^8 | -4.1562E-03 | -3.7335E-02 |
| x^2 y^10 | -1.6483E-03 | -1.4988E-02 |
| x^0 y^12 | -2.7533E-04 | -2.4914E-03 |
| x^14 y^0 | 6.7541E-05 | 4.8660E-04 |
| x^12 y^2 | 4.8007E-04 | 3.3473E-03 |
| x^10 y^4 | 1.4352E-03 | 1.0062E-02 |
| x^8 y^6 | 2.4112E-03 | 1.6722E-02 |
| x^6 y^8 | 2.4038E-03 | 1.6801E-02 |
| x^4 y^10 | 1.4459E-03 | 1.0059E-02 |
| x^2 y^12 | 4.7488E-04 | 3.3924E-03 |
| x^0 y^14 | 6.8361E-05 | 4.7720E-04 |
| x^16 y^0 | -6.3627E-06 | -4.0112E-05 |
| x^14 y^2 | -5.1810E-05 | -3.1308E-04 |
| x^12 y^4 | -1.8014E-04 | -1.0992E-03 |
| x^10 y^6 | -3.6394E-04 | -2.1873E-03 |
| x^8 y^8 | -4.5417E-04 | -2.7373E-03 |
| x^6 y^10 | -3.6305E-04 | -2.2070E-03 |
| x^4 y^12 | -1.8164E-04 | -1.0991E-03 |
| x^2 y^14 | -5.1026E-05 | -3.2008E-04 |
| x^0 y^16 | -6.4671E-06 | -3.8833E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.85 | mm | 0.0354 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.474 | mm | 0.0278 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -4.296 | mm | 0.0344 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.714 | mm | 0.0377 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.504 | mm | 0.028 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -23.256 | mm | 0.186 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 8.865) deg | 1.32 | mm | 0.0264 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (11.745, 0) deg | 1.76 | mm | 0.0352 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (11.7465, 8.864) deg | 2.2 | mm | 0.044 | printed | tables and text next to them |

## Printed but not compared

- Total length 7.811 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 7.811.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.921 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -4.334), `f_element3` (calculated 4.755): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- **Doubtful value** `ih_y`: printed 1.32, calculated 1.381. The printed field angles belong to an
  image of 4.60 x 3.68 x 2.76 mm. The printed heights are those of embodiment 3, so they were
  probably copied.
- **Doubtful value** `ih_x`: printed 1.76, calculated 1.84. The printed field angles belong to an
  image of 4.60 x 3.68 x 2.76 mm. The printed heights are those of embodiment 3, so they were
  probably copied.
- **Doubtful value** `ih_d`: printed 2.2, calculated 2.3. The printed field angles belong to an
  image of 4.60 x 3.68 x 2.76 mm. The printed heights are those of embodiment 3, so they were
  probably copied.
- A second AI compared the numbers with the source. What it found is corrected here: the polynomial
  order in the description and a note.
