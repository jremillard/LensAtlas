# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US11886041B2/embodiment-6
- source: US11886041B2
- example: Embodiment 6, tables 16, 17, 18
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.8
- half_field_deg: 59.995
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by CHANGZHOU RAYTECH OPTRONICS CO., LTD., from the patent "Camera optical lens".
It has 8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The
focal length is 1.8 mm at f/1.8, with a half field of 59.995 degrees toward the corner of the image.
The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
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
- Stop: surface 5.
- Entrance pupil diameter 1.
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.755), (53.455, 0), (54.177, 46.0963).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.009 | 0.578 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | -28.571 | 0.609 | air | R2 in the patent |
| 3 | XY polynomial | 2.826 | 0.42 | 1.6501 / 21.44 | R3 in the patent, element 2 |
| 4 | XY polynomial | 3.833 | 0.486 | air | R4 in the patent |
| 5 | sphere | infinity | -0.054 | air | S1 in the patent, stop |
| 6 | even asphere | 4.276 | 0.25 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | 3.548 | 0.04 | air | R6 in the patent |
| 8 | even asphere | 2.04 | 0.825 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.994 | 0.211 | air | R8 in the patent |
| 10 | even asphere | -7.105 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 7.164 | 0.161 | air | R10 in the patent |
| 12 | even asphere | -9.416 | 0.529 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 14.458 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 5.725 | 0.529 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.03 | 0.055 | air | R14 in the patent |
| 16 | even asphere | 1.379 | 0.394 | 1.5661 / 37.7 | R15 in the patent, element 8 |
| 17 | even asphere | 0.614 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.275 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.874 | 9.1716E-02 | -4.6930E-02 | 1.9205E-02 | -5.7858E-03 | 1.2268E-03 | -1.7613E-04 | 1.6272E-05 |
| 2 | 50 | 3.5058E-01 | -3.7736E-01 | 5.7189E-01 | -7.1054E-01 | 6.3770E-01 | -3.7887E-01 | 1.3858E-01 |
| 6 | 1.0131 | 7.6501E-02 | 1.5023E-01 | -7.8962E-01 | 2.6046E+00 | -4.6685E+00 | 4.1390E+00 | -1.4603E+00 |
| 7 | 7.0726 | -1.8982E-01 | 4.4718E-01 | -1.1202E+00 | 1.8625E+00 | -1.5240E+00 | 3.2742E-01 | 7.9337E-02 |
| 8 | 1.0246 | -2.0673E-01 | 4.0799E-01 | -1.1107E+00 | 2.1926E+00 | -3.1257E+00 | 2.9827E+00 | -1.6219E+00 |
| 9 | 0.67149 | -1.4287E-01 | 4.2591E-02 | 2.2038E-01 | -6.3614E-01 | 8.2163E-01 | -5.6024E-01 | 1.8744E-01 |
| 10 | 39.939 | -4.6159E-01 | 1.3570E-01 | 3.1037E-01 | -2.3216E-01 | -4.3513E-01 | 9.0710E-01 | -6.0650E-01 |
| 11 | -0.99645 | -2.2453E-01 | -3.6331E-02 | 5.8407E-01 | -9.8935E-01 | 9.1718E-01 | -4.8866E-01 | 1.3803E-01 |
| 12 | 43.062 | 1.0730E-01 | -2.5285E-01 | 3.6660E-01 | -3.0617E-01 | 1.0863E-01 | 1.5351E-02 | -2.0249E-02 |
| 13 | 28.752 | 1.5269E-01 | -7.6309E-01 | 5.8779E-01 | 1.8375E-02 | -2.5687E-01 | 1.3929E-01 | -2.7728E-02 |
| 14 | 6.963 | 3.6949E-01 | -8.5440E-01 | 1.0066E+00 | -6.2740E-01 | 6.6104E-02 | 1.5986E-01 | -1.0484E-01 |
| 15 | -0.70083 | 5.4052E-01 | -7.7259E-01 | 1.7298E+00 | -2.2734E+00 | 1.7030E+00 | -7.6820E-01 | 2.0789E-01 |
| 16 | -1.035 | -4.3863E-01 | 4.3981E-02 | 3.0110E-01 | -3.2540E-01 | 1.6999E-01 | -5.1463E-02 | 9.2088E-03 |
| 17 | -2.9288 | -2.6040E-01 | 2.1587E-01 | -1.1904E-01 | 4.3981E-02 | -1.0960E-02 | 1.8174E-03 | -1.9222E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -8.7285E-07 | 2.0659E-08 |
| 2 | -2.7919E-02 | 2.3421E-03 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 3.6494E-01 | 0 |
| 9 | 0 | 0 |
| 10 | 1.4201E-01 | 0 |
| 11 | -1.6132E-02 | 0 |
| 12 | 3.7339E-03 | 0 |
| 13 | 1.4961E-03 | 0 |
| 14 | 2.7378E-02 | -2.6910E-03 |
| 15 | -3.1116E-02 | 1.9804E-03 |
| 16 | -9.0769E-04 | 3.8112E-05 |
| 17 | 1.1739E-05 | -3.1507E-07 |

| term | surface 3 | surface 4 |
|---|---|---|
| K | 3.9799 | 12.481 |
| x^4 y^0 | 1.2697E-01 | 1.6277E-01 |
| x^2 y^2 | 2.5383E-01 | 3.2682E-01 |
| x^0 y^4 | 1.2699E-01 | 1.6257E-01 |
| x^6 y^0 | -2.8955E-01 | 1.2394E-01 |
| x^4 y^2 | -8.6912E-01 | 3.5448E-01 |
| x^2 y^4 | -8.6453E-01 | 3.6880E-01 |
| x^0 y^6 | -2.8886E-01 | 1.2630E-01 |
| x^8 y^0 | 1.5060E+00 | -4.6231E-01 |
| x^6 y^2 | 6.0229E+00 | -1.7977E+00 |
| x^4 y^4 | 9.0419E+00 | -2.5875E+00 |
| x^2 y^6 | 5.9922E+00 | -1.9007E+00 |
| x^0 y^8 | 1.5030E+00 | -4.7278E-01 |
| x^10 y^0 | -4.6347E+00 | 2.9559E+00 |
| x^8 y^2 | -2.3176E+01 | 1.4771E+01 |
| x^6 y^4 | -4.6357E+01 | 2.9108E+01 |
| x^4 y^6 | -4.6347E+01 | 2.9151E+01 |
| x^2 y^8 | -2.3101E+01 | 1.5029E+01 |
| x^0 y^10 | -4.6314E+00 | 2.9776E+00 |
| x^12 y^0 | 9.3343E+00 | -7.3028E+00 |
| x^10 y^2 | 5.6018E+01 | -4.3751E+01 |
| x^8 y^4 | 1.4000E+02 | -1.1015E+02 |
| x^6 y^6 | 1.8674E+02 | -1.4695E+02 |
| x^4 y^8 | 1.4005E+02 | -1.0839E+02 |
| x^2 y^10 | 5.5988E+01 | -4.3775E+01 |
| x^0 y^12 | 9.3363E+00 | -7.2789E+00 |
| x^14 y^0 | -1.1944E+01 | 9.1506E+00 |
| x^12 y^2 | -8.3608E+01 | 6.3573E+01 |
| x^10 y^4 | -2.5077E+02 | 1.9403E+02 |
| x^8 y^6 | -4.1814E+02 | 3.2848E+02 |
| x^6 y^8 | -4.1801E+02 | 3.2037E+02 |
| x^4 y^10 | -2.5101E+02 | 1.8850E+02 |
| x^2 y^12 | -8.3655E+01 | 6.2790E+01 |
| x^0 y^14 | -1.1947E+01 | 9.0395E+00 |
| x^16 y^0 | 9.3175E+00 | -4.4670E+00 |
| x^14 y^2 | 7.4530E+01 | -3.5298E+01 |
| x^12 y^4 | 2.6087E+02 | -1.2573E+02 |
| x^10 y^6 | 5.2180E+02 | -2.5887E+02 |
| x^8 y^8 | 6.5213E+02 | -3.1813E+02 |
| x^6 y^10 | 5.2162E+02 | -2.4672E+02 |
| x^4 y^12 | 2.6088E+02 | -1.2179E+02 |
| x^2 y^14 | 7.4516E+01 | -3.4440E+01 |
| x^0 y^16 | 9.3151E+00 | -4.3863E+00 |
| x^18 y^0 | -4.0177E+00 | 0 |
| x^16 y^2 | -3.6166E+01 | 0 |
| x^14 y^4 | -1.4475E+02 | 0 |
| x^12 y^6 | -3.3748E+02 | 0 |
| x^10 y^8 | -5.0604E+02 | 0 |
| x^8 y^10 | -5.0618E+02 | 0 |
| x^6 y^12 | -3.3709E+02 | 0 |
| x^4 y^14 | -1.4432E+02 | 0 |
| x^2 y^16 | -3.6100E+01 | 0 |
| x^0 y^18 | -4.0157E+00 | 0 |
| x^20 y^0 | 7.2551E-01 | 0 |
| x^18 y^2 | 7.2624E+00 | 0 |
| x^16 y^4 | 3.2736E+01 | 0 |
| x^14 y^6 | 8.7076E+01 | 0 |
| x^12 y^8 | 1.5226E+02 | 0 |
| x^10 y^10 | 1.8281E+02 | 0 |
| x^8 y^12 | 1.5236E+02 | 0 |
| x^6 y^14 | 8.6769E+01 | 0 |
| x^4 y^16 | 3.2476E+01 | 0 |
| x^2 y^18 | 7.2404E+00 | 0 |
| x^0 y^20 | 7.2546E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.988 | mm | 0.0319 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 14.088 | mm | 0.113 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -43.478 | mm | 0.348 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 1.99 | mm | 0.0159 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.16 | mm | 0.0413 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -10.36 | mm | 0.0829 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.644 | mm | 0.0132 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.394 | mm | 0.0192 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.755) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.455, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.177, 46.0963) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.398 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.398.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.054 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 14.21), `f_element5` (calculated -5.21): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
