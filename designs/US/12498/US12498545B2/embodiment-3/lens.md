# Miniature camera lens with Forbes surfaces, 6 elements, 2.749 mm, f/1.91

- lens: US12498545B2/embodiment-3
- source: US12498545B2
- example: Embodiment 3, tables 5, 6
- type: miniature camera lens
- elements: 6
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.749
- f_number: 1.91
- half_field_deg: 42.513
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small lens system". It has 6 elements
with 12 surfaces with Forbes Qcon polynomials up to order 30. The focal length is 2.749 mm at
f/1.91, with a half field of 42.513 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: 1.4383.
- Half field: 42.5132 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5725 | 0.1 | 1.535 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 2.5375 | 0.1306 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 1.672 | 0.3975 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | -3.6487 | 0.101 | air | S5 in the patent, Forbes Qcon |
| 5 | -2.7843 | 0.13 | 1.634 / 23.9 | S6 in the patent, element 3, Forbes Qcon |
| 6 | infinity | 0.3132 | air | S7 in the patent, Forbes Qcon |
| 7 | 2.3376 | 0.1545 | 1.67 / 19.4 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 2.1658 | 0.3824 | air | S9 in the patent, Forbes Qcon |
| 9 | -6.0252 | 0.4785 | 1.5441 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | -0.5614 | 0.1372 | air | S11 in the patent, Forbes Qcon |
| 11 | -2.0165 | 0.2456 | 1.535 / 56 | S12 in the patent, element 6, Forbes Qcon |
| 12 | 0.7453 | 0.2794 | air | S13 in the patent, Forbes Qcon |
| 13 | infinity | 0.11 | 1.5168 / 64.17 | S14 in the patent |
| 14 | infinity | 0.62 | air | S15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -26.534 | 0.73 | -6.27780E-02 | 3.10334E-03 | 5.83589E-04 | -2.27840E-04 | -3.97946E-05 | -4.61474E-05 | -4.98788E-05 | -3.49469E-05 | -1.76321E-05 | 0 | 0 | 0 | 0 | 0 |
| 2 | 10.7604 | 0.738989 | -1.53353E-01 | -2.23730E-03 | -5.86991E-03 | -3.06786E-03 | -1.54182E-03 | -7.91587E-04 | -4.07137E-04 | -1.71602E-04 | -5.95317E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2.60738 | 0.807361 | -9.91216E-02 | -7.12531E-03 | 8.28016E-04 | 2.20250E-03 | 1.43630E-03 | 6.34073E-04 | 2.43474E-04 | 7.97533E-05 | 2.00665E-05 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.512861 | 0.75 | -6.19386E-02 | -1.35876E-03 | 2.12215E-03 | 5.21734E-04 | 3.21382E-04 | 6.25713E-04 | 4.99891E-04 | 3.93648E-04 | 2.88658E-04 | 1.99607E-04 | 1.24703E-04 | 7.36478E-05 | 3.65122E-05 | 1.13354E-05 |
| 5 | 0 | 0.73 | -1.52779E-02 | -5.20902E-03 | 2.23470E-03 | -1.10554E-03 | -1.23221E-04 | -2.98252E-04 | -2.82326E-04 | -2.28753E-04 | -1.83984E-04 | -1.16396E-04 | -6.76773E-05 | -2.72553E-05 | -9.90030E-06 | 6.55853E-07 |
| 6 | -71.6111 | 0.833748 | -1.37772E-02 | -1.79318E-02 | 2.64695E-03 | 4.30024E-04 | 9.64743E-04 | -4.85192E-04 | -9.09019E-04 | -9.68338E-04 | -7.54007E-04 | -4.82638E-04 | -2.61203E-04 | -1.24250E-04 | -4.75062E-05 | -1.29121E-05 |
| 7 | -58.9305 | 0.819232 | -4.04419E-02 | -1.45925E-02 | 1.97260E-03 | -1.00530E-03 | -1.23831E-04 | -1.83354E-04 | -5.48970E-05 | -1.68400E-05 | -1.34236E-05 | 8.65003E-06 | -5.62579E-06 | 3.04958E-08 | -2.99752E-05 | 2.89486E-06 |
| 8 | 0 | 1.03743 | -2.54213E-01 | 4.12711E-02 | 1.19620E-02 | 1.06268E-03 | 9.35044E-04 | 4.03221E-03 | 3.82711E-03 | 2.91337E-03 | 2.04224E-03 | 1.68058E-03 | 1.24141E-03 | 7.71965E-04 | 3.15534E-04 | 8.37659E-05 |
| 9 | -85.8271 | 1.16732 | -4.37154E-01 | -5.62688E-02 | 2.79009E-04 | 1.59662E-03 | 1.04290E-02 | 2.04534E-02 | 6.92316E-03 | -1.13822E-02 | -1.8140E-02 | -1.25199E-02 | -4.84646E-03 | -4.65557E-04 | 4.57616E-04 | 2.25514E-04 |
| 10 | -6.59096 | 1.41557 | -5.26698E-01 | 1.77222E-02 | -6.16299E-03 | 7.44698E-02 | 4.37293E-02 | 9.10838E-03 | -3.76037E-02 | -2.80096E-02 | 4.11292E-04 | 2.19454E-02 | 2.34922E-02 | 1.88448E-02 | 7.59480E-03 | 2.05740E-03 |
| 11 | -94.222 | 1.70028 | -2.73131E-01 | 6.29338E-02 | -2.30051E-03 | -2.04080E-02 | 1.70040E-02 | -8.36071E-03 | 4.73322E-03 | -1.94020E-03 | 1.63748E-03 | -1.69917E-03 | 4.00237E-04 | -1.90429E-04 | 9.15026E-05 | -2.10654E-04 |
| 12 | -3.19771 | 2.10194 | -1.55764E+00 | 2.17243E-01 | -1.14213E-01 | 4.15200E-02 | -3.50240E-03 | 2.28704E-02 | 9.88194E-03 | 1.21151E-02 | 5.66880E-03 | 2.50370E-03 | -2.05989E-04 | -8.88517E-04 | -4.99325E-04 | -2.20681E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: paraxial focus from the last surface, compared with the printed distance to the image |  | 0.62 | mm | 0.02 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent prints neither focal length nor field angle for the lens. The half field here is
  calculated from the printed half height of the image, 2.52 mm, so that height is not among the
  expected values.
- At this angle the real chief ray, with its distortion, lands at about 2.55 mm; 2.52 mm belongs to
  about 42.1 degrees.
- The patent prints no F-number. The entrance pupil diameter is calculated from the printed
  semi-aperture of the stop surface.
- The radius of S4 is printed as 1.6720 in table 5 and as 1.57195 in table 6. 1.672 is used; with it
  the axis is sharper.
- **Misprints corrected**: surface 4 (S5 in the patent), Q0 (order 4): -6.19386E+02 is printed,
  -6.19386E-02 is used; surface 10 (S11 in the patent), Q6 (order 16): -3.76037E-01 is printed,
  -3.76037E-02 is used; surface 12 (S13 in the patent), Q7 (order 18): 1.21151E-01 is printed,
  1.21151E-02 is used. With the printed numbers the light does not focus; with these it does.
- A second AI compared the numbers with the source. What it found is corrected here: the index of
  the glass 1.5441, which had been cut to 1.544, and the entrance pupil.
