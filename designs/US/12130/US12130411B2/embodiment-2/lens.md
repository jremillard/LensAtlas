# Miniature camera lens with freeform surfaces, 6 elements, 4.25 mm, f/1.85

- lens: US12130411B2/embodiment-2
- source: US12130411B2
- example: Embodiment 2, tables 4, 5, 6
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 1.85
- half_field_deg: 42.505
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 12) and 10 even aspheres. The
focal length is 4.25 mm at f/1.85, with a half field of 42.505 degrees toward the corner of the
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
- Stop: surface 3.
- Entrance pupil diameter 2.297.
- Fields, field angle in deg as (x, y): (0, 0), (0, 29.225), (36.84, 0), (36.2486, 28.8062).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | 2.195 | 0.642 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | XY polynomial | 8.793 | 0.038 | air | R2 in the patent |
| 3 | sphere | infinity | 0.032 | air | S1 in the patent, stop |
| 4 | even asphere | 3.922 | 0.27 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 5 | even asphere | 3.086 | 0.546 | air | R4 in the patent |
| 6 | even asphere | -32.304 | 0.617 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | 5.556 | 0.102 | air | R6 in the patent |
| 8 | even asphere | 2.715 | 0.313 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 1.72 | 0.113 | air | R8 in the patent |
| 10 | even asphere | 2.808 | 1.057 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -1.425 | 0.597 | air | R10 in the patent |
| 12 | even asphere | -9.989 | 0.491 | 1.5438 / 56.03 | R11 in the patent, element 6 |
| 13 | even asphere | 1.67 | 0.5 | air | R12 in the patent |
| 14 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R13 in the patent |
| 15 | sphere | infinity | 0.372 | air | R14 in the patent, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -7.4251 | -7.2386E-02 | 9.6773E-02 | -6.4623E-02 | 2.5916E-02 | -1.1048E-03 | 0 | 0 |
| 5 | -3.5627 | -2.1580E-02 | 5.1086E-02 | -7.4587E-02 | 1.2585E-01 | -1.1142E-01 | 4.2216E-02 | 0 |
| 6 | 81.901 | -4.5326E-02 | 6.0801E-03 | -1.8404E-01 | 5.6810E-01 | -1.0070E+00 | 1.0169E+00 | -5.5612E-01 |
| 7 | -76.682 | -3.2201E-01 | 9.4969E-01 | -2.0130E+00 | 2.5696E+00 | -2.0949E+00 | 1.0494E+00 | -2.9381E-01 |
| 8 | -61.2 | -4.3401E-01 | 1.1114E+00 | -2.1193E+00 | 2.5466E+00 | -2.0631E+00 | 1.1252E+00 | -3.9747E-01 |
| 9 | -29.864 | -3.3166E-01 | 7.1245E-01 | -1.0629E+00 | 9.8487E-01 | -5.9796E-01 | 2.4116E-01 | -6.2903E-02 |
| 10 | -61.276 | -1.9204E-01 | 4.0501E-01 | -5.0772E-01 | 3.8392E-01 | -1.8270E-01 | 5.4695E-02 | -9.9532E-03 |
| 11 | -2.4824 | -2.2471E-02 | 1.9130E-03 | 4.2980E-03 | -3.2381E-03 | 2.3412E-03 | -8.8220E-04 | 1.6650E-04 |
| 12 | 7.2859 | -8.3252E-02 | 2.3847E-02 | -5.0826E-03 | 1.3789E-03 | -2.7782E-04 | 3.3223E-05 | -2.2709E-06 |
| 13 | -5.4641 | -6.2667E-02 | 2.4020E-02 | -6.9393E-03 | 1.3973E-03 | -1.9223E-04 | 1.7419E-05 | -9.8256E-07 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 1.2746E-01 | 0 |
| 7 | 3.5322E-02 | 0 |
| 8 | 8.2934E-02 | -7.7926E-03 |
| 9 | 9.6618E-03 | -6.6200E-04 |
| 10 | 1.0050E-03 | -4.3220E-05 |
| 11 | -1.5395E-05 | 5.5729E-07 |
| 12 | 8.2319E-08 | -1.2218E-09 |
| 13 | 3.1187E-08 | -4.2692E-10 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -0.3257 | -89.511 |
| x^4 y^0 | 5.4164E-03 | -5.6669E-02 |
| x^2 y^2 | 1.0453E-02 | -1.1416E-01 |
| x^0 y^4 | 5.3565E-03 | -5.7050E-02 |
| x^6 y^0 | -2.5144E-03 | 8.1288E-02 |
| x^4 y^2 | -6.9532E-03 | 2.4557E-01 |
| x^2 y^4 | -7.8774E-03 | 2.4603E-01 |
| x^0 y^6 | -2.5509E-03 | 8.2001E-02 |
| x^8 y^0 | 1.6218E-03 | -7.9444E-02 |
| x^6 y^2 | 6.2750E-03 | -3.1985E-01 |
| x^4 y^4 | 1.1775E-02 | -4.7883E-01 |
| x^2 y^6 | 7.6289E-03 | -3.1997E-01 |
| x^0 y^8 | 1.6968E-03 | -7.9564E-02 |
| x^10 y^0 | -1.6112E-03 | 3.8795E-02 |
| x^8 y^2 | -8.3569E-03 | 1.9544E-01 |
| x^6 y^4 | -1.8809E-02 | 3.8847E-01 |
| x^4 y^6 | -1.9973E-02 | 3.8532E-01 |
| x^2 y^8 | -8.5306E-03 | 1.9423E-01 |
| x^0 y^10 | -1.6233E-03 | 3.8212E-02 |
| x^12 y^0 | -7.5010E-04 | -8.2968E-03 |
| x^10 y^2 | -4.2274E-03 | -4.9978E-02 |
| x^8 y^4 | -1.0076E-02 | -1.2401E-01 |
| x^6 y^6 | -1.2560E-02 | -1.6271E-01 |
| x^4 y^8 | -9.8061E-03 | -1.2107E-01 |
| x^2 y^10 | -4.5094E-03 | -4.9345E-02 |
| x^0 y^12 | -7.5744E-04 | -7.9634E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 5.171 | mm | 0.0414 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -24.188 | mm | 0.194 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -8.621 | mm | 0.069 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -7.812 | mm | 0.0625 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 1.896 | mm | 0.0152 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.582 | mm | 0.0207 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 29.225) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (36.84, 0) deg | 3.2 | mm | 0.064 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (36.2486, 28.8062) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful values** `f_element2` (calculated -24.49), `f_element4` (calculated -7.909): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.5461 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
