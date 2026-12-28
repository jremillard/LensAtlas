# Wide-angle lens with freeform surfaces, 7 elements, 1.77 mm, f/1.95

- lens: US11662554B2/embodiment-2
- source: US11662554B2
- example: Embodiment 2, tables 4, 5, 6
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 1.95
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd., from the patent "Camera optical lens". It has 7
elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.77 mm at f/1.95, with a half field of 60 degrees toward the corner of the image. The
free form corrects the distortion of the rectangular image, so x, y and the diagonal are different.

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
- Entrance pupil diameter 0.908.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.455), (53.8, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.108 | 0.667 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | -5.213 | 0.1 | air | R2 in the patent |
| 3 | even asphere | 4.673 | 0.391 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 4 | even asphere | 2.752 | 0.565 | air | R4 in the patent |
| 5 | sphere | infinity | -0.065 | air | S1 in the patent, stop |
| 6 | even asphere | 2.687 | 0.836 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -1.957 | 0.221 | air | R6 in the patent |
| 8 | even asphere | 18.87 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 3.479 | 0.09 | air | R8 in the patent |
| 10 | even asphere | -16.79 | 0.593 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -358.255 | 0.109 | air | R10 in the patent |
| 12 | even asphere | 29.941 | 0.581 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -0.947 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 1.07 | 0.359 | 1.6153 / 26 | R13 in the patent, element 7 |
| 15 | even asphere | 0.59 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.45 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 9.8635 | 5.9865E-01 | -1.8931E+00 | 6.2270E+00 | -1.5623E+01 | 2.7229E+01 | -3.1189E+01 | 2.2243E+01 |
| 4 | -4.1964 | 1.9639E-01 | -1.8751E-01 | 1.9781E+00 | -9.3538E+00 | 2.9819E+01 | -6.0909E+01 | 7.6703E+01 |
| 6 | -7.628 | 7.8024E-02 | 3.2041E-02 | -3.4924E-01 | 8.0611E-01 | -9.6759E-01 | 2.6585E-01 | 0 |
| 7 | 2.7515 | -7.0488E-02 | 4.5874E-02 | 7.0485E-01 | -3.7955E+00 | 1.1268E+01 | -2.1393E+01 | 2.5094E+01 |
| 8 | -10 | -4.2165E-01 | 4.4855E-01 | -7.8105E-01 | 1.2602E+00 | -1.7614E+00 | 1.9835E+00 | -2.2561E+00 |
| 9 | -9.991 | -2.4634E-01 | 1.1763E-01 | 5.5700E-01 | -1.7770E+00 | 2.7176E+00 | -2.4792E+00 | 1.3748E+00 |
| 10 | 9.7036 | 3.4352E-02 | -4.5569E-01 | 1.6709E+00 | -3.2105E+00 | 3.6107E+00 | -2.3663E+00 | 8.4024E-01 |
| 11 | 10 | 7.9268E-02 | -7.3321E-01 | 1.4573E+00 | -2.4018E+00 | 2.8445E+00 | -2.1737E+00 | 1.0090E+00 |
| 12 | 10 | 3.3910E-01 | -9.2426E-01 | 1.6135E+00 | -2.0625E+00 | 1.7801E+00 | -9.9975E-01 | 3.4587E-01 |
| 13 | -0.75826 | 5.1229E-01 | -8.3708E-01 | 1.5462E+00 | -1.7872E+00 | 1.2973E+00 | -6.0634E-01 | 1.7775E-01 |
| 14 | -2.0984 | -3.5447E-01 | 1.3258E-01 | 6.5472E-02 | -1.0564E-01 | 6.0317E-02 | -1.9601E-02 | 3.7454E-03 |
| 15 | -2.8896 | -2.1885E-01 | 1.4980E-01 | -6.7499E-02 | 1.9341E-02 | -3.2558E-03 | 2.2017E-04 | 1.9906E-05 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -8.9033E+00 | 1.5161E+00 |
| 4 | -5.3726E+01 | 1.5865E+01 |
| 6 | 0 | 0 |
| 7 | -1.6292E+01 | 4.4123E+00 |
| 8 | 1.8678E+00 | -6.4259E-01 |
| 9 | -4.3046E-01 | 5.8799E-02 |
| 10 | -1.2561E-01 | 0 |
| 11 | -2.5610E-01 | 2.7068E-02 |
| 12 | -6.6214E-02 | 5.3370E-03 |
| 13 | -2.9610E-02 | 2.1285E-03 |
| 14 | -3.8754E-04 | 1.6608E-05 |
| 15 | -4.6271E-06 | 2.4259E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -20 | -4.0592 |
| x^4 y^0 | 1.0069E-01 | 9.4790E-01 |
| x^2 y^2 | 2.0201E-01 | 1.8988E+00 |
| x^0 y^4 | 1.0096E-01 | 9.4907E-01 |
| x^6 y^0 | -6.0143E-02 | -2.1441E+00 |
| x^4 y^2 | -1.8092E-01 | -6.4458E+00 |
| x^2 y^4 | -1.8120E-01 | -6.4372E+00 |
| x^0 y^6 | -6.0501E-02 | -2.1502E+00 |
| x^8 y^0 | 2.6516E-02 | 5.2501E+00 |
| x^6 y^2 | 1.0619E-01 | 2.1034E+01 |
| x^4 y^4 | 1.5933E-01 | 3.1522E+01 |
| x^2 y^6 | 1.0659E-01 | 2.1006E+01 |
| x^0 y^8 | 2.6662E-02 | 5.2625E+00 |
| x^10 y^0 | -7.9141E-03 | -1.0260E+01 |
| x^8 y^2 | -3.9575E-02 | -5.1340E+01 |
| x^6 y^4 | -7.9076E-02 | -1.0266E+02 |
| x^4 y^6 | -7.9233E-02 | -1.0264E+02 |
| x^2 y^8 | -3.9628E-02 | -5.1326E+01 |
| x^0 y^10 | -7.9194E-03 | -1.0268E+01 |
| x^12 y^0 | 1.5698E-03 | 1.3942E+01 |
| x^10 y^2 | 9.4141E-03 | 8.3666E+01 |
| x^8 y^4 | 2.3531E-02 | 2.0911E+02 |
| x^6 y^6 | 3.1362E-02 | 2.7893E+02 |
| x^4 y^8 | 2.3551E-02 | 2.0921E+02 |
| x^2 y^10 | 9.3533E-03 | 8.3700E+01 |
| x^0 y^12 | 1.5635E-03 | 1.3934E+01 |
| x^14 y^0 | -1.9581E-04 | -1.2322E+01 |
| x^12 y^2 | -1.3704E-03 | -8.6249E+01 |
| x^10 y^4 | -4.1169E-03 | -2.5864E+02 |
| x^8 y^6 | -6.8581E-03 | -4.3126E+02 |
| x^6 y^8 | -6.8544E-03 | -4.3115E+02 |
| x^4 y^10 | -4.1044E-03 | -2.5888E+02 |
| x^2 y^12 | -1.3666E-03 | -8.6251E+01 |
| x^0 y^14 | -1.9575E-04 | -1.2315E+01 |
| x^16 y^0 | 1.3726E-05 | 6.6894E+00 |
| x^14 y^2 | 1.1007E-04 | 5.3505E+01 |
| x^12 y^4 | 3.8600E-04 | 1.8726E+02 |
| x^10 y^6 | 7.7308E-04 | 3.7459E+02 |
| x^8 y^8 | 9.6366E-04 | 4.6800E+02 |
| x^6 y^10 | 7.7010E-04 | 3.7452E+02 |
| x^4 y^12 | 3.9020E-04 | 1.8723E+02 |
| x^2 y^14 | 1.1650E-04 | 5.3473E+01 |
| x^0 y^16 | 1.4205E-05 | 6.6976E+00 |
| x^18 y^0 | -4.0206E-07 | -1.9994E+00 |
| x^16 y^2 | -3.6535E-06 | -1.7985E+01 |
| x^14 y^4 | -1.4708E-05 | -7.1984E+01 |
| x^12 y^6 | -3.3805E-05 | -1.6810E+02 |
| x^10 y^8 | -5.2040E-05 | -2.5174E+02 |
| x^8 y^10 | -5.0448E-05 | -2.5204E+02 |
| x^6 y^12 | -3.3805E-05 | -1.6800E+02 |
| x^4 y^14 | -1.7139E-05 | -7.1699E+01 |
| x^2 y^16 | -4.2880E-06 | -1.8019E+01 |
| x^0 y^18 | -5.3062E-07 | -2.0031E+00 |
| x^20 y^0 | 0 | 2.4784E-01 |
| x^18 y^2 | 0 | 2.4761E+00 |
| x^16 y^4 | 0 | 1.1150E+01 |
| x^14 y^6 | 0 | 2.9824E+01 |
| x^12 y^8 | 0 | 5.2067E+01 |
| x^10 y^10 | 0 | 6.2536E+01 |
| x^8 y^12 | 0 | 5.2216E+01 |
| x^6 y^14 | 0 | 2.9796E+01 |
| x^4 y^16 | 0 | 1.1016E+01 |
| x^2 y^18 | 0 | 2.5174E+00 |
| x^0 y^20 | 0 | 2.4528E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -7.011 | mm | 0.0561 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -10.626 | mm | 0.085 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.214 | mm | 0.0177 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -6.251 | mm | 0.05 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -32.273 | mm | 0.258 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.692 | mm | 0.0135 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.969 | mm | 0.0238 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.455) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.8, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.987 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.987.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.065 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -10.73), `f_element4` (calculated -6.312): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
