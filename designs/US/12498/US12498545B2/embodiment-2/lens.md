# Miniature camera lens with Forbes surfaces, 6 elements, 2.715 mm, f/1.94

- lens: US12498545B2/embodiment-2
- source: US12498545B2
- example: Embodiment 2, tables 3, 4
- type: miniature camera lens
- elements: 6
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.715
- f_number: 1.94
- half_field_deg: 42.87
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small lens system". It has 6 elements
with 12 surfaces with Forbes Qcon polynomials up to order 30. The focal length is 2.715 mm at
f/1.94, with a half field of 42.87 degrees.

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
- Entrance pupil diameter: 1.4019.
- Half field: 42.8699 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5613 | 0.1 | 1.535 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 2.5264 | 0.1284 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 1.4644 | 0.4113 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | -4.0313 | 0.05 | air | S5 in the patent, Forbes Qcon |
| 5 | -2.9268 | 0.1 | 1.64 / 23.4 | S6 in the patent, element 3, Forbes Qcon |
| 6 | infinity | 0.36 | air | S7 in the patent, Forbes Qcon |
| 7 | 1.8469 | 0.1314 | 1.67 / 19.4 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 1.7843 | 0.3775 | air | S9 in the patent, Forbes Qcon |
| 9 | 34.2167 | 0.5774 | 1.5441 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | -0.6075 | 0.1223 | air | S11 in the patent, Forbes Qcon |
| 11 | -2.0283 | 0.14 | 1.535 / 56 | S12 in the patent, element 6, Forbes Qcon |
| 12 | 0.647 | 0.1716 | air | S13 in the patent, Forbes Qcon |
| 13 | infinity | 0.11 | 1.5168 / 64.17 | S14 in the patent |
| 14 | infinity | 0.62 | air | S15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -27.9001 | 0.73 | -6.04104E-02 | 7.29635E-03 | -3.46219E-04 | -3.18956E-04 | -4.16535E-05 | -3.38414E-05 | -3.08271E-05 | -1.42076E-05 | -1.40438E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | 10.3413 | 0.738989 | -1.41845E-01 | 6.68887E-03 | -5.70441E-03 | -1.73410E-03 | -6.64481E-04 | -2.28723E-04 | -5.71519E-05 | -5.82286E-06 | 8.17799E-06 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2.21262 | 0.799362 | -1.07499E-01 | -1.09418E-02 | -4.25071E-03 | -2.48214E-04 | -3.81525E-04 | -3.92041E-04 | -2.27952E-04 | -8.51312E-05 | -1.64975E-05 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2.75671 | 0.75 | -6.57364E-02 | 8.62415E-03 | 1.45624E-03 | 1.14252E-03 | 3.58127E-04 | 4.10270E-04 | 3.45596E-04 | 3.39071E-04 | 3.10529E-04 | 2.43940E-04 | 1.61423E-04 | 9.95879E-05 | 4.57168E-05 | 1.39752E-05 |
| 5 | 0 | 0.73 | -1.34002E-02 | 1.58170E-03 | -6.48523E-04 | -2.15808E-04 | -8.87213E-04 | -3.02523E-04 | -2.3613E-04 | -1.51501E-04 | -7.50032E-05 | -2.41267E-05 | -1.11805E-05 | 8.14583E-06 | 5.45146E-06 | 4.49935E-06 |
| 6 | -71.6111 | 0.833749 | 4.02475E-03 | -1.33817E-02 | 4.45351E-04 | 1.77691E-03 | 2.31012E-04 | -5.20084E-04 | -1.27220E-03 | -9.81503E-04 | -5.13078E-04 | -1.28298E-04 | 3.84875E-05 | 5.57810E-05 | 1.79874E-05 | 1.52807E-06 |
| 7 | -58.9305 | 0.793615 | -6.06815E-02 | -1.55337E-02 | 1.75935E-03 | -1.46039E-03 | -5.68402E-05 | -4.34471E-04 | -8.26906E-05 | -9.11119E-05 | -2.22621E-05 | -1.53839E-05 | -8.54024E-06 | -1.03987E-06 | -3.44142E-06 | 1.35372E-06 |
| 8 | 0 | 1.03743 | -3.86713E-01 | 6.40493E-02 | 5.74747E-03 | 1.48314E-03 | 1.81021E-03 | 5.56221E-03 | 3.40943E-03 | 1.63947E-03 | 1.28032E-03 | 1.70043E-03 | 1.57521E-03 | 1.00254E-03 | 4.03701E-04 | 9.59306E-05 |
| 9 | -85.8271 | 1.16732 | -6.77942E-01 | -9.93101E-02 | 2.97555E-02 | 1.59753E-02 | 2.53625E-04 | 9.97788E-03 | 1.13306E-02 | -2.42484E-03 | -1.59219E-02 | -1.81315E-02 | -1.20727E-02 | -5.23416E-03 | -1.43166E-03 | -1.91978E-04 |
| 10 | -6.1332 | 1.41667 | -3.74515E-01 | 9.16217E-02 | 9.01284E-02 | 4.45540E-02 | 1.14296E-02 | -3.96078E-03 | -1.79881E-02 | -1.47736E-02 | 2.70190E-03 | 1.43757E-02 | 1.35734E-02 | 7.11346E-03 | 2.22400E-03 | 3.74170E-04 |
| 11 | -94.222 | 1.70028 | -7.64951E-01 | 2.83287E-01 | -1.22308E-01 | 1.01485E-02 | 1.08383E-02 | -7.55670E-03 | -1.17260E-02 | -7.23864E-03 | -3.38662E-03 | -4.82584E-03 | -3.50672E-03 | -3.97780E-03 | -2.53444E-03 | -1.21221E-03 |
| 12 | -4.94343 | 2.10194 | -1.74104E+00 | 2.17446E-01 | -8.33999E-02 | 1.20756E-01 | 6.89421E-02 | 8.07603E-02 | 2.34168E-02 | -3.28138E-03 | -2.58383E-02 | -2.26509E-02 | -1.49610E-02 | -5.69551E-03 | -1.66976E-03 | -1.19166E-04 |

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
- **Misprints corrected**: surface 7 (S8 in the patent), Q0 (order 4): -6.06815E+02 is printed,
  -6.06815E-02 is used. With the printed numbers the light does not focus; with these it does.
- **Misprint corrected** at surface 1 (S2 in the patent), K: the patent prints -2.79001E-01, the
  table here has -2.79001E+01. With it the light on the axis comes together within 1 µm.
- A second AI compared the numbers with the source. What it found is corrected here: the index of
  the glass 1.5441, which had been cut to 1.544, and the entrance pupil.
