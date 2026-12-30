# Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.39 to 2.47

- lens: US11796824B2/example-2
- source: US11796824B2
- example: Example 2, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.39 to 2.47
- half_field_deg: 68.4 to 66.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Image forming optical
system, projection type display device, and imaging apparatus". It has 23 elements with 4 aspheric
surfaces. The focal length is 1 to 1.1 mm at f/2.39 to 2.47, with a half field of 68.4 to 66.5
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 31.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d24 | d27 | d40 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.39 | 68.4 | 19.5952 | 2.7914 | 0.4142 |
| 2 | 1.1 | 2.47 | 66.5 | 18.3401 | 3.2528 | 1.2079 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.8855 | 1.1207 | 1.53158 / 55.08 | asphere |
| 2 | -116.6671 | 0.8436 | air | asphere |
| 3 | 9.6495 | 0.3602 | 1.7725 / 49.60 |  |
| 4 | 4.8145 | 0.9983 | air |  |
| 5 | 7.2425 | 0.2502 | 1.84666 / 23.78 |  |
| 6 | 3.6787 | 1.0012 | air |  |
| 7 | 6.6646 | 0.2201 | 1.7725 / 49.60 |  |
| 8 | 2.905 | 3.4082 | air |  |
| 9 | -4.0598 | 1.3636 | 1.48749 / 70.44 |  |
| 10 | -13.5331 | 0.0821 | air |  |
| 11 | -9.7629 | 1.492 | 1.51742 / 52.43 |  |
| 12 | -6.3859 | 0.448 | air |  |
| 13 | 17.7308 | 0.9969 | 1.80518 / 25.45 |  |
| 14 | -63.0826 | 0.7237 | air |  |
| 15 | infinity | 0.964 | 1.7725 / 49.60 |  |
| 16 | -11.8063 | 8.7657 | air |  |
| 17 | 7.5722 | 2.5109 | 1.497 / 81.61 |  |
| 18 | -7.5722 | 0.2602 | 1.84666 / 23.78 |  |
| 19 | 5.9857 | 3.2424 | 1.59282 / 68.62 |  |
| 20 | -8.6865 | 0.7441 | air |  |
| 21 | -14.2751 | 0.8005 | 1.51633 / 64.06 | asphere |
| 22 | -9.4643 | 5.2866 | air | asphere |
| 23 | 12.8331 | 1.6965 | 1.84666 / 23.78 |  |
| 24 | -2161.283 | d24 | air |  |
| 25 | 10.758 | 0.2001 | 1.84666 / 23.78 |  |
| 26 | 4.8489 | 1.5972 | 1.8061 / 33.27 |  |
| 27 | -41.826 | d27 | air |  |
| 28 | -69.1947 | 0.1801 | 1.84666 / 23.78 |  |
| 29 | 4.1228 | 0.9922 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.9241 | air |  |
| 31 | infinity | 0.1205 | air | stop |
| 32 | 9.3787 | 0.6609 | 1.80518 / 25.42 |  |
| 33 | -14.7696 | 2.8534 | air |  |
| 34 | -5.0032 | 0.5421 | 1.713 / 53.87 |  |
| 35 | -3.7019 | 0.5905 | air |  |
| 36 | -3.142 | 0.2001 | 1.79952 / 42.22 |  |
| 37 | 6.6287 | 1.3838 | 1.497 / 81.61 |  |
| 38 | -7.2179 | 0.1853 | air |  |
| 39 | 27.1496 | 1.639 | 1.497 / 81.54 |  |
| 40 | -4.7038 | d40 | air |  |
| 41 | 53.6276 | 1.0001 | 1.84666 / 23.78 |  |
| 42 | -19.7826 | 2.5705 | air |  |
| 43 | infinity | 4.6031 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | 0.6004 | 1.48749 / 70.44 | plane plate |
| 45 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.830027822 | 2.869374890771E-02 | -3.299929746577E-03 | 8.166012153013E-04 | -3.11271928059E-05 | -2.374801897281E-04 | 8.754343195923E-05 | -3.26931365442E-08 | -5.021070925974E-06 | 6.064468053091E-07 | 1.100171385039E-07 | -2.453187568112E-08 | -6.792559219672E-10 | 4.330890413731E-10 | -1.12175874172E-11 | -3.688508438723E-12 | 1.984973264886E-13 | 1.237666496467E-14 | -8.823002842859E-16 |
| 2 | -6.000000057 | 2.962654473749E-02 | -5.868414673488E-03 | 2.461203018737E-03 | -1.034461654788E-03 | 1.066902568921E-04 | 5.452195942905E-05 | -9.270559242202E-06 | -2.996804302782E-06 | 6.399879086401E-07 | 7.333894898362E-08 | -2.133806443529E-08 | -6.237491947594E-10 | 3.666859203401E-10 | -4.789593849984E-12 | -3.197201381918E-12 | 1.228696384604E-13 | 1.11476203074E-14 | -6.155581092616E-16 |
| 21 | 0 | -4.188811056957E-19 | 4.078550707994E-03 | -8.470023346477E-04 | 3.292097295554E-04 | 1.303224035697E-04 | -1.443103723102E-04 | -1.616711316188E-05 | 2.081522226272E-05 | 1.584589079253E-06 | -1.833895838873E-06 | -1.101410904527E-07 | 1.055290392507E-07 | 4.571503994962E-09 | -3.78533494274E-09 | -9.790055352736E-11 | 7.555390953944E-11 | 8.232369203414E-13 | -6.350879312296E-13 |
| 22 | 0 | 1.256464094061E-18 | 6.176117839635E-03 | -1.923238003894E-03 | 8.291783934328E-04 | 1.922483329714E-04 | -2.463446035635E-04 | 3.792877511567E-06 | 2.562245053794E-05 | -1.27716691014E-06 | -1.617348568267E-06 | 6.271410106051E-08 | 7.104172082428E-08 | -1.053113092945E-09 | -2.136018176847E-09 | -1.83629693993E-12 | 3.828470812865E-11 | 1.546312366102E-13 | -2.987391910178E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 1 | mm | 0.004 | printed | Table 5 |
| f_2 | focal length (absolute value) | position 2 | 1.1 | mm | 0.0044 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The aspheric table names surfaces 23 and 24. The lens table marks 21 and 22 as aspheric; the
  values are used there.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
