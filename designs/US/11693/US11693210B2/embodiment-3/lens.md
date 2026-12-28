# Miniature camera lens with freeform surfaces, 5 elements, 8.85 mm, f/2.23

- lens: US11693210B2/embodiment-3
- source: US11693210B2
- example: Embodiment 3, tables 7, 8, 9
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.85
- f_number: 2.23
- half_field_deg: 13.715
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 8.85 mm at f/2.23, with a half field of 13.715 degrees toward the corner of the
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.41), (11.09, 0), (11.0475, 8.3307).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.989 | air | S1 in the patent, stop |
| 2 | even asphere | 2.291 | 1.87 | 1.5438 / 56.03 | R1 in the patent, element 1 |
| 3 | even asphere | -8.72 | 0.126 | air | R2 in the patent |
| 4 | even asphere | -8.067 | 0.256 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 5.315 | 1.159 | air | R4 in the patent |
| 6 | even asphere | 7.642 | 0.4 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -15.002 | 0.05 | air | R6 in the patent |
| 8 | even asphere | 6.218 | 0.25 | 1.5438 / 56.03 | R7 in the patent, element 4 |
| 9 | even asphere | 1.592 | 1.891 | air | R8 in the patent |
| 10 | XY polynomial | -8.842 | 0.757 | 1.5346 / 55.69 | R9 in the patent, element 5 |
| 11 | XY polynomial | -6.575 | 0.5 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.34 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.093185 | -4.9177E-04 | 6.0744E-04 | -9.8858E-04 | 7.9812E-04 | -3.6047E-04 | 8.2566E-05 | -8.0191E-06 |
| 3 | 13.023 | -4.2593E-02 | 9.7660E-02 | -8.6024E-02 | 4.4776E-02 | -1.3933E-02 | 2.3721E-03 | -1.6957E-04 |
| 4 | -9.947 | -1.0046E-01 | 2.2718E-01 | -2.3911E-01 | 1.5623E-01 | -6.4189E-02 | 1.5963E-02 | -2.1581E-03 |
| 5 | 8.3158 | -6.7665E-02 | 1.4737E-01 | -1.6339E-01 | 1.1394E-01 | -4.7817E-02 | 1.1058E-02 | -1.0110E-03 |
| 6 | -32.607 | -3.1778E-02 | -4.4436E-02 | 3.2299E-02 | -6.8713E-02 | 6.1191E-02 | -2.5217E-02 | 4.1803E-03 |
| 7 | -10 | -1.2243E-01 | 2.1114E-01 | -3.2690E-01 | 2.6568E-01 | -1.2290E-01 | 3.0211E-02 | -2.9685E-03 |
| 8 | -7.7679 | -3.3947E-01 | 6.4666E-01 | -7.8372E-01 | 6.2661E-01 | -3.1368E-01 | 8.7993E-02 | -1.0673E-02 |
| 9 | -7.2551 | -4.0921E-02 | 1.9048E-01 | -2.2692E-01 | 1.7399E-01 | -8.7307E-02 | 2.5198E-02 | -3.1108E-03 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 1.1909E-04 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 7.1712E-05 |
| 9 | 0 |

| term | surface 10 | surface 11 |
|---|---|---|
| K | -9.5419 | -6.0297 |
| x^4 y^0 | -2.5149E-02 | -3.9150E-02 |
| x^2 y^2 | -4.8907E-02 | -7.7832E-02 |
| x^0 y^4 | -2.3643E-02 | -3.6783E-02 |
| x^6 y^0 | 1.0223E-02 | 8.2356E-03 |
| x^4 y^2 | 2.9893E-02 | 2.6716E-02 |
| x^2 y^4 | 3.0176E-02 | 2.6191E-02 |
| x^0 y^6 | 1.0029E-02 | 8.1182E-03 |
| x^8 y^0 | -2.4612E-03 | 3.0927E-03 |
| x^6 y^2 | -9.4513E-03 | 1.0764E-02 |
| x^4 y^4 | -1.4531E-02 | 1.6245E-02 |
| x^2 y^6 | -9.3587E-03 | 1.1304E-02 |
| x^0 y^8 | -2.6804E-03 | 2.6076E-03 |
| x^10 y^0 | -5.8145E-04 | -6.6497E-03 |
| x^8 y^2 | -2.9800E-03 | -3.2984E-02 |
| x^6 y^4 | -5.7238E-03 | -6.6147E-02 |
| x^4 y^6 | -5.7862E-03 | -6.6015E-02 |
| x^2 y^8 | -2.9139E-03 | -3.3016E-02 |
| x^0 y^10 | -4.7895E-04 | -6.5200E-03 |
| x^12 y^0 | 8.9315E-04 | 4.3190E-03 |
| x^10 y^2 | 5.3588E-03 | 2.5991E-02 |
| x^8 y^4 | 1.3358E-02 | 6.5128E-02 |
| x^6 y^6 | 1.7958E-02 | 8.6692E-02 |
| x^4 y^8 | 1.3402E-02 | 6.5110E-02 |
| x^2 y^10 | 5.3953E-03 | 2.6014E-02 |
| x^0 y^12 | 9.8607E-04 | 4.3641E-03 |
| x^14 y^0 | -3.3426E-04 | -1.5577E-03 |
| x^12 y^2 | -2.3410E-03 | -1.0905E-02 |
| x^10 y^4 | -7.0663E-03 | -3.2728E-02 |
| x^8 y^6 | -1.1767E-02 | -5.4505E-02 |
| x^6 y^8 | -1.1756E-02 | -5.4540E-02 |
| x^4 y^10 | -7.0001E-03 | -3.2685E-02 |
| x^2 y^12 | -2.3033E-03 | -1.0904E-02 |
| x^0 y^14 | -3.3340E-04 | -1.5546E-03 |
| x^16 y^0 | 5.5744E-05 | 3.3114E-04 |
| x^14 y^2 | 4.4195E-04 | 2.6426E-03 |
| x^12 y^4 | 1.5348E-03 | 9.2376E-03 |
| x^10 y^6 | 3.0716E-03 | 1.8470E-02 |
| x^8 y^8 | 3.8259E-03 | 2.3117E-02 |
| x^6 y^10 | 3.0681E-03 | 1.8453E-02 |
| x^4 y^12 | 1.5707E-03 | 9.2469E-03 |
| x^2 y^14 | 4.4090E-04 | 2.6423E-03 |
| x^0 y^16 | 3.5407E-05 | 3.3050E-04 |
| x^18 y^0 | -3.5358E-06 | -3.8841E-05 |
| x^16 y^2 | -3.0430E-05 | -3.5102E-04 |
| x^14 y^4 | -1.2040E-04 | -1.4049E-03 |
| x^12 y^6 | -2.7517E-04 | -3.2828E-03 |
| x^10 y^8 | -4.1304E-04 | -4.9198E-03 |
| x^8 y^10 | -4.2246E-04 | -4.9209E-03 |
| x^6 y^12 | -2.8637E-04 | -3.2902E-03 |
| x^4 y^14 | -1.1271E-04 | -1.4061E-03 |
| x^2 y^16 | -4.1293E-05 | -3.5017E-04 |
| x^0 y^18 | -1.4258E-06 | -4.0274E-05 |
| x^20 y^0 | 0 | 1.9448E-06 |
| x^18 y^2 | 0 | 1.9890E-05 |
| x^16 y^4 | 0 | 9.0402E-05 |
| x^14 y^6 | 0 | 2.4088E-04 |
| x^12 y^8 | 0 | 4.2166E-04 |
| x^10 y^10 | 0 | 5.0289E-04 |
| x^8 y^12 | 0 | 4.2810E-04 |
| x^6 y^14 | 0 | 2.4703E-04 |
| x^4 y^16 | 0 | 9.2359E-05 |
| x^2 y^18 | 0 | 1.7305E-05 |
| x^0 y^20 | 0 | 2.0076E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.85 | mm | 0.0354 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.537 | mm | 0.0283 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -4.769 | mm | 0.0382 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 7.647 | mm | 0.0612 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.997 | mm | 0.032 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 42.814 | mm | 0.343 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 8.41) deg | 1.32 | mm | 0.0264 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (11.09, 0) deg | 1.76 | mm | 0.0352 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (11.0475, 8.3307) deg | 2.2 | mm | 0.044 | printed | tables and text next to them |

## Printed but not compared

- Total length 7.809 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 7.809.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.989 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -4.811), `f_element3` (calculated 7.714): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
