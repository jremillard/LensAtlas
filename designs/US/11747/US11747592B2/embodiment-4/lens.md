# Miniature camera lens with freeform surfaces, 5 elements, 8.85 mm, f/2.23

- lens: US11747592B2/embodiment-4
- source: US11747592B2
- example: Embodiment 4, tables 10, 11, 12
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.85
- f_number: 2.23
- half_field_deg: 13.955
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 16) and 8 even aspheres. The
focal length is 8.85 mm at f/2.23, with a half field of 13.955 degrees toward the corner of the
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.485), (11.245, 0), (11.2435, 8.4801).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.921 | air | S1 in the patent, stop |
| 2 | XY polynomial | 2.4 | 1.846 | 1.5438 / 56.03 | R1 in the patent, element 1 |
| 3 | XY polynomial | -6.568 | 0.19 | air | R2 in the patent |
| 4 | even asphere | -9.845 | 0.278 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 4.057 | 1.097 | air | R4 in the patent |
| 6 | even asphere | 102.625 | 0.428 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -3.237 | 0.05 | air | R6 in the patent |
| 8 | even asphere | 76.923 | 0.25 | 1.5438 / 56.03 | R7 in the patent, element 4 |
| 9 | even asphere | 1.861 | 1.987 | air | R8 in the patent |
| 10 | even asphere | -10.361 | 0.634 | 1.5346 / 55.69 | R9 in the patent, element 5 |
| 11 | even asphere | -62.5 | 0.5 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.34 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 10 | -5.5117E-02 | 8.3100E-02 | -5.5430E-02 | 1.8338E-02 | 1.0730E-03 | -3.1723E-03 | 1.0244E-03 |
| 5 | 4.7032 | -5.9405E-02 | 7.0527E-02 | -4.7809E-02 | 1.4126E-02 | 5.4226E-03 | -5.2085E-03 | 1.1532E-03 |
| 6 | 10 | -1.7886E-02 | -1.0434E-02 | -9.5430E-02 | 1.3027E-01 | -8.2294E-02 | 2.5366E-02 | -2.9043E-03 |
| 7 | -8.9645 | 1.5850E-01 | -4.1650E-01 | 4.5300E-01 | -3.0460E-01 | 1.2376E-01 | -2.8201E-02 | 2.8351E-03 |
| 8 | 10 | 1.5764E-01 | -4.0957E-01 | 5.7367E-01 | -4.5995E-01 | 2.1600E-01 | -5.7443E-02 | 7.5044E-03 |
| 9 | -6.5629 | 3.4222E-02 | 3.3583E-02 | -9.6651E-03 | -1.2724E-02 | 1.1103E-02 | -3.6918E-03 | 4.4282E-04 |
| 10 | 3.3582 | -4.2390E-02 | 2.2856E-02 | -1.6402E-02 | 1.0065E-02 | -3.9101E-03 | 8.9533E-04 | -1.0874E-04 |
| 11 | 12.775 | -6.1904E-02 | 2.0749E-02 | -1.0705E-02 | 3.3580E-03 | -1.3913E-04 | -3.1988E-04 | 1.2138E-04 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -1.1148E-04 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -3.2392E-04 | 0 |
| 9 | 0 | 0 |
| 10 | 5.4306E-06 | 0 |
| 11 | -1.9378E-05 | 1.2283E-06 |

| term | surface 2 | surface 3 |
|---|---|---|
| K | -0.089257 | 9.0592 |
| x^4 y^0 | 1.1811E-04 | -6.4429E-05 |
| x^2 y^2 | 2.6679E-04 | -1.9766E-04 |
| x^0 y^4 | 1.0900E-04 | -6.0871E-05 |
| x^6 y^0 | -3.1037E-04 | 1.9882E-02 |
| x^4 y^2 | -9.8785E-04 | 6.0174E-02 |
| x^2 y^4 | -9.7540E-04 | 5.9885E-02 |
| x^0 y^6 | -2.8161E-04 | 1.9968E-02 |
| x^8 y^0 | -2.3308E-04 | -1.4877E-02 |
| x^6 y^2 | -8.6278E-04 | -5.9976E-02 |
| x^4 y^4 | -1.2730E-03 | -8.9927E-02 |
| x^2 y^6 | -8.8405E-04 | -5.9546E-02 |
| x^0 y^8 | -2.4252E-04 | -1.4951E-02 |
| x^10 y^0 | 4.6087E-04 | 7.5161E-03 |
| x^8 y^2 | 2.2911E-03 | 3.7615E-02 |
| x^6 y^4 | 4.5770E-03 | 7.5364E-02 |
| x^4 y^6 | 4.5800E-03 | 7.5180E-02 |
| x^2 y^8 | 2.3011E-03 | 3.7453E-02 |
| x^0 y^10 | 4.6286E-04 | 7.5256E-03 |
| x^12 y^0 | -2.7374E-04 | -2.5114E-03 |
| x^10 y^2 | -1.6572E-03 | -1.4935E-02 |
| x^8 y^4 | -4.1439E-03 | -3.7399E-02 |
| x^6 y^6 | -5.5389E-03 | -4.9853E-02 |
| x^4 y^8 | -4.1516E-03 | -3.7373E-02 |
| x^2 y^10 | -1.6520E-03 | -1.4975E-02 |
| x^0 y^12 | -2.7547E-04 | -2.4925E-03 |
| x^14 y^0 | 6.7454E-05 | 4.8678E-04 |
| x^12 y^2 | 4.7960E-04 | 3.3459E-03 |
| x^10 y^4 | 1.4364E-03 | 1.0061E-02 |
| x^8 y^6 | 2.4114E-03 | 1.6706E-02 |
| x^6 y^8 | 2.4026E-03 | 1.6799E-02 |
| x^4 y^10 | 1.4421E-03 | 1.0070E-02 |
| x^2 y^12 | 4.7563E-04 | 3.3831E-03 |
| x^0 y^14 | 6.8253E-05 | 4.7754E-04 |
| x^16 y^0 | -6.3477E-06 | -4.0068E-05 |
| x^14 y^2 | -5.1728E-05 | -3.1227E-04 |
| x^12 y^4 | -1.8026E-04 | -1.0972E-03 |
| x^10 y^6 | -3.6383E-04 | -2.1798E-03 |
| x^8 y^8 | -4.5420E-04 | -2.7308E-03 |
| x^6 y^10 | -3.6243E-04 | -2.2045E-03 |
| x^4 y^12 | -1.8117E-04 | -1.0984E-03 |
| x^2 y^14 | -5.1109E-05 | -3.1823E-04 |
| x^0 y^16 | -6.4509E-06 | -3.8820E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.85 | mm | 0.0354 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.474 | mm | 0.0278 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -4.275 | mm | 0.0342 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.714 | mm | 0.0377 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.499 | mm | 0.028 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -23.256 | mm | 0.186 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 8.485) deg | 1.32 | mm | 0.0264 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (11.245, 0) deg | 1.76 | mm | 0.0352 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (11.2435, 8.4801) deg | 2.2 | mm | 0.044 | printed | tables and text next to them |

## Printed but not compared

- Total length 7.81 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 7.81.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.921 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -4.312), `f_element3` (calculated 4.755): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source. What it found is corrected here: the polynomial
  order in the description.
