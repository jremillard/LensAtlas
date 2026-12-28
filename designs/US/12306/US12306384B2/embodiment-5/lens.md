# Miniature camera lens with Forbes surfaces, 9 elements, 5.695 mm, f/1.51

- lens: US12306384B2/embodiment-5
- source: US12306384B2
- example: Embodiment 5, tables 9, 10
- type: miniature camera lens
- elements: 9
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.695
- f_number: 1.51
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small wide-angle lens system". It has
9 elements with 18 surfaces with Forbes Qcon polynomials up to order 30. The focal length is 5.695
mm at f/1.51, with a half field of 41.9 degrees.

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
- Entrance pupil diameter: 3.7717.
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0054 | 0.4772 | 1.5441 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 2.9685 | 0.08 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 2.5677 | 0.9124 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | 31.4457 | 0.05 | air | S5 in the patent, Forbes Qcon |
| 5 | 39.2047 | 0.36 | 1.67 / 19.4 | S6 in the patent, element 3, Forbes Qcon |
| 6 | 6.4727 | 0.3792 | air | S7 in the patent, Forbes Qcon |
| 7 | 9.4146 | 0.3843 | 1.615 / 25.9 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 10.9923 | 0.1 | air | S9 in the patent, Forbes Qcon |
| 9 | 41.0365 | 0.3602 | 1.535 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | 10.2651 | 0.2069 | air | S11 in the patent, Forbes Qcon |
| 11 | 79.8662 | 0.4485 | 1.5441 / 56 | S12 in the patent, element 6, Forbes Qcon |
| 12 | -9.6591 | 0.1068 | air | S13 in the patent, Forbes Qcon |
| 13 | 23.7259 | 0.6457 | 1.5441 / 56 | S14 in the patent, element 7, Forbes Qcon |
| 14 | -39.4875 | 0.1417 | air | S15 in the patent, Forbes Qcon |
| 15 | 3.1364 | 0.5163 | 1.5441 / 56 | S16 in the patent, element 8, Forbes Qcon |
| 16 | 5.1879 | 0.8052 | air | S17 in the patent, Forbes Qcon |
| 17 | -32.7155 | 0.3974 | 1.535 / 56 | S18 in the patent, element 9, Forbes Qcon |
| 18 | 2.775 | 0.1276 | air | S19 in the patent, Forbes Qcon |
| 19 | infinity | 0.11 | 1.5168 / 64.17 | S20 in the patent |
| 20 | infinity | 0.69 | air | S21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.04834 | 1.76418 | -1.39586E-01 | -2.82185E-02 | 1.02640E-03 | 1.00527E-03 | -1.09439E-04 | -5.68269E-05 | 6.60207E-06 | -8.56689E-06 | 4.50142E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.66243 | 1.69713 | -4.06760E-01 | 2.92730E-02 | -2.17768E-03 | -4.87346E-04 | 8.96644E-05 | 4.34472E-05 | -2.44841E-05 | 5.53689E-06 | -4.35267E-07 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.40402 | 1.68191 | -2.07799E-01 | 4.91469E-02 | -1.22592E-03 | -1.24392E-03 | 1.95602E-04 | 7.64247E-05 | -2.52436E-05 | 6.74219E-06 | 1.22434E-06 | 0 | 0 | 0 | 0 | 0 |
| 4 | -44.1045 | 1.56708 | -5.69994E-02 | 1.67101E-02 | -4.64728E-03 | 2.38839E-03 | -7.96540E-04 | 1.48069E-04 | -1.47797E-04 | 1.00023E-04 | -1.79203E-05 | 0 | 0 | 0 | 0 | 0 |
| 5 | -96.3018 | 1.5905 | -5.75944E-03 | 1.56104E-02 | -5.47361E-03 | 3.02602E-03 | -1.21801E-03 | 1.82044E-04 | -1.13574E-04 | 1.20691E-04 | -3.29871E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | 13.258 | 1.84972 | -2.88171E-02 | -1.44388E-02 | -5.07864E-03 | 6.91871E-03 | 7.71692E-03 | 7.84436E-03 | 4.00758E-03 | 1.37918E-03 | 1.97737E-04 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 1.46332 | -1.91854E-01 | -6.51724E-03 | 1.58900E-03 | 7.07237E-04 | 1.36997E-04 | -4.47245E-05 | 1.19681E-05 | -8.90972E-06 | 1.76466E-06 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 2.43663 | -4.84175E-01 | 1.60244E-01 | -3.69329E-02 | -6.98602E-02 | 1.26868E-02 | 4.33844E-02 | 3.96864E-02 | 2.11317E-02 | 6.97189E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 2.02041 | -8.28927E-03 | 2.39428E-02 | -6.56126E-03 | -3.91949E-03 | 2.15525E-03 | -1.20764E-03 | 8.99787E-04 | -6.56711E-04 | 2.65832E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 2.26205 | -3.13115E-01 | 6.81921E-02 | -1.08442E-02 | 2.04277E-03 | 5.37650E-03 | -1.45154E-03 | 2.28174E-04 | -7.34551E-04 | 1.76614E-04 | 0 | 0 | 0 | 0 | 0 |
| 11 | 14.4265 | 2.14597 | -4.49812E-02 | -1.61583E-02 | -2.87174E-03 | 2.16892E-04 | -3.19657E-04 | -3.01168E-04 | 3.47864E-04 | 2.90983E-05 | -1.30007E-05 | 0 | 0 | 0 | 0 | 0 |
| 12 | 5.50259 | 2.25998 | -3.63333E-02 | 1.75735E-02 | 4.90717E-03 | 3.08989E-03 | 4.65764E-04 | -1.32272E-03 | 2.38109E-04 | 3.81317E-05 | 1.04630E-05 | 0 | 0 | 0 | 0 | 0 |
| 13 | -98.942 | 2.3835 | -3.58060E-01 | -1.19546E-01 | 4.51597E-02 | -2.45902E-03 | 7.57197E-03 | -1.15329E-03 | 4.80386E-04 | -2.38813E-04 | -6.10500E-05 | 0 | 0 | 0 | 0 | 0 |
| 14 | 3.46665 | 3.32734 | -7.09510E-01 | 2.20365E-01 | 1.87410E-01 | 1.12421E-02 | 4.57807E-02 | -3.77056E-02 | -4.05876E-02 | -2.67875E-02 | -3.39225E-03 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | 3.28325 | -4.44600E+00 | 1.24866E-01 | -7.46022E-02 | -1.09693E-01 | 2.98200E-02 | 5.71505E-02 | 3.66351E-02 | 6.46945E-03 | 3.56155E-03 | 8.04800E-04 | -3.33591E-03 | -2.26066E-03 | -2.66765E-04 | -4.00129E-06 |
| 16 | 0 | 3.71451 | -2.65083E+00 | 4.97265E-01 | -3.91427E-02 | -5.51679E-02 | -1.03080E-02 | -1.58329E-03 | -2.42852E-03 | -6.74230E-03 | 1.84273E-04 | 1.84895E-03 | -9.19968E-04 | 1.78517E-04 | -4.43429E-04 | -2.79739E-04 |
| 17 | 66.0923 | 4.38759 | -1.24496E+00 | 1.19321E+00 | -5.85631E-01 | 2.57781E-01 | -1.03654E-01 | 1.25594E-02 | -2.78704E-02 | 4.34172E-03 | -4.00808E-03 | 5.19983E-04 | -3.54567E-03 | -7.38706E-04 | -3.04820E-03 | -1.70783E-03 |
| 18 | -13.8474 | 4.93685 | -3.39395E+00 | 3.54865E-01 | -3.46334E-01 | 8.02169E-02 | -8.20768E-03 | 9.95816E-02 | 2.19020E-02 | 1.03316E-02 | -1.96096E-02 | -7.11581E-03 | -2.49300E-03 | -2.94824E-04 | -1.28649E-03 | -5.25453E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: paraxial focus from the last surface, compared with the printed distance to the image |  | 0.69 | mm | 0.02 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 41.9 deg | 5.251 | mm | 0.105 | printed | tables and text next to them |

## Printed but not compared

- The patent does not print the focal length. The value in the header, 5.695 mm, is calculated.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read by an AI: radii, distances and glasses from the patent's text, the
  coefficients from the images of FIG. 13A to 17B, because the patent has these tables only as
  pictures. The radii of both agree. An independent ray tracer then tested the lens: with every
  table the axis is sharp within 1 µm up to f/1.51.
- The entrance pupil diameter is the calculated focal length divided by the printed F-number. The
  rim of the stop in the table is slightly larger.
- The image height is calculated from the printed ratio TL/ImagH and the total length of the table.
- A second AI compared the numbers with the source. What it found is corrected here: the index of
  the glass 1.5441, which had been cut to 1.544.
