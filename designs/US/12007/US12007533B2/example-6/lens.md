# Miniature camera lens, 7 elements, 4.06 mm, f/1.49

- lens: US12007533B2/example-6
- source: US12007533B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 1.49
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including seven lenses of +−++−+−, ++−+−+−, +−−+−+−, +−+−++− or +−++++− refractive powers".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.06 mm at f/1.49, with a half field
of 44.5 degrees.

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
- Half field: 44.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.62 | air | stop in the patent, stop |
| 2 | 1.9734 | 0.721 | 1.56 / 58.4 | 1 in the patent, element 1, asphere |
| 3 | 4.9739 | 0.2093 | air | 2 in the patent, asphere |
| 4 | -10.0707 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -26.0767 | 0.0478 | air | 4 in the patent, asphere |
| 6 | 6.1788 | 0.23 | 1.62 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 5.4862 | 0.2085 | air | 6 in the patent, asphere |
| 8 | 42.3446 | 0.6297 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -5.2326 | 0.5936 | air | 8 in the patent, asphere |
| 10 | 3.2188 | 0.3367 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 2.6005 | 0.1794 | air | 10 in the patent, asphere |
| 12 | 7.2179 | 0.4396 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -4.205 | 0.6516 | air | 12 in the patent, asphere |
| 14 | -3.5639 | 0.23 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 2.7501 | 0.17 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2427 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.134 | -6.0705E-03 | 1.2016E-02 | -2.5007E-02 | 1.5089E-02 | 1.7058E-02 | -3.7576E-02 | 2.7501E-02 |
| 3 | -1 | -1.1771E-02 | -2.0758E-02 | 2.4986E-03 | 4.8217E-02 | -1.2348E-01 | 1.5162E-01 | -1.0036E-01 |
| 4 | -1 | 3.8224E-03 | 9.9911E-03 | -1.6545E-01 | 4.9905E-01 | -7.4241E-01 | 6.617E-01 | -3.5991E-01 |
| 5 | -99 | 9.8079E-03 | 6.8886E-02 | -5.5713E-01 | 1.6516E+00 | -2.7161E+00 | 2.7378E+00 | -1.6865E+00 |
| 6 | -99 | -2.5488E-02 | 8.4228E-02 | -5.8049E-01 | 1.4275E+00 | -2.0421E+00 | 1.8344E+00 | -1.0244E+00 |
| 7 | 8.1026 | -7.4299E-02 | 3.8241E-02 | 5.0211E-02 | -4.1008E-01 | 9.2571E-01 | -1.0828E+00 | 7.1771E-01 |
| 8 | 15.2882 | -6.6458E-02 | 7.5926E-02 | -2.7701E-01 | 6.094E-01 | -8.9971E-01 | 8.425E-01 | -4.8078E-01 |
| 9 | 2.1893 | -5.4147E-02 | -1.7878E-02 | 8.2942E-02 | -1.8585E-01 | 2.2744E-01 | -1.6959E-01 | 7.532E-02 |
| 10 | -1 | -8.8607E-02 | 5.6103E-02 | -8.6538E-02 | 9.2785E-02 | -5.9788E-02 | 2.3024E-02 | -5.2384E-03 |
| 11 | -25.8621 | 7.5889E-02 | -1.2945E-01 | 8.0473E-02 | -2.5395E-02 | 2.2139E-03 | 1.0962E-03 | -3.9417E-04 |
| 12 | 2.2049 | -1.3312E-03 | 4.4722E-02 | -7.1683E-02 | 4.6147E-02 | -1.7025E-02 | 3.7014E-03 | -4.5874E-04 |
| 13 | -0.7621 | 6.2451E-02 | 6.0076E-04 | -1.1865E-02 | 5.4146E-03 | -1.637E-03 | 3.5567E-04 | -4.8322E-05 |
| 14 | -0.2705 | -8.4223E-02 | 3.0612E-02 | -4.2507E-03 | 7.1606E-04 | -1.975E-04 | 3.5759E-05 | -3.524E-06 |
| 15 | -0.4581 | -1.1711E-01 | 4.4947E-02 | -1.345E-02 | 2.8842E-03 | -4.4686E-04 | 4.8238E-05 | -3.3602E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -9.3864E-03 | 1.2335E-03 |
| 3 | 3.4137E-02 | -4.6753E-03 |
| 4 | 1.0989E-01 | -1.431E-02 |
| 5 | 5.802E-01 | -8.4614E-02 |
| 6 | 3.2768E-01 | -4.5693E-02 |
| 7 | -2.5405E-01 | 3.7416E-02 |
| 8 | 1.5081E-01 | -1.9918E-02 |
| 9 | -1.8245E-02 | 1.8146E-03 |
| 10 | 6.4994E-04 | -3.3833E-05 |
| 11 | 5.1681E-05 | -2.5036E-06 |
| 12 | 2.9558E-05 | -7.5418E-07 |
| 13 | 3.5463E-06 | -1.0664E-07 |
| 14 | 1.7938E-07 | -3.7375E-09 |
| 15 | 1.3365E-07 | -2.2912E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.35 | mm | 0.0428 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -24.76 | mm | 0.198 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -87.29 | mm | 0.698 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.57 | mm | 0.0686 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -25.97 | mm | 0.208 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.93 | mm | 0.0394 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.5 deg | 4.12 | mm | 0.0824 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -90.4344): weak element with index printed to two
  decimals (calc -90.4 vs -87.29).
- **Doubtful value** `ih` (calculated 4.24899): the printed height may be that of the image sensor,
  or a rounded field angle.
