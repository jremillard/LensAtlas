# Direct-view finder, angular magnification 0.595

- lens: US9798121B2/example-1-finder
- source: US9798121B2
- example: Example 1, observation optical system, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A direct-view finder by Fujifilm from the patent "Finder and imaging apparatus": the eye looks
through it and sees the scene 0.595 times as large as without it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic constant as K where 1+K stands in the usual formula (1 is a sphere).
  Here 1 is subtracted.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d11 | d13 |
|---|---|---|
| 1 | 1.3313 | 1.4779 |
| 2 | 2.1817 | 0.6275 |
| 3 | 0.5317 | 2.2775 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.235 | 2.79 | 1.91082 / 35.25 |  |
| 2 | 26.9147 | 2.2257 | air |  |
| 3 | 37.3522 | 0.75 | 1.816 / 46.62 |  |
| 4 | 8.4129 | 3.0591 | air |  |
| 5 | -27.1686 | 0.9 | 1.80462 / 40.77 | asphere |
| 6 | 348.8534 | 2.1892 | air | asphere |
| 7 | infinity | 5.7 | 1.8515 / 40.78 | plane plate |
| 8 | infinity | 5.7 | 1.8515 / 40.78 | plane plate |
| 9 | infinity | 0.1 | air |  |
| 10 | 30.2836 | 0.8 | 1.90366 / 31.31 |  |
| 11 | 17.1164 | d11 | air |  |
| 12 | 14.6078 | 3.38 | 1.883 / 40.76 |  |
| 13 | -48.7245 | d13 | air |  |
| 14 | 40.6872 | 1 | 1.684 / 31.30 | asphere |
| 15 | 18.7611 | 13.8413 | air | asphere |
| 16 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.68531533 | 2.0402403E-03 | -1.5660358E-04 | -5.8151172E-05 | -4.9308257E-05 | 2.6146767E-05 | -4.4375384E-06 | 2.665201E-07 | 2.2379409E-08 | -3.1146059E-09 | -1.190003E-09 | 3.3810099E-10 | -3.1998496E-11 | 1.0759893E-12 | 0 |
| 6 | -5.9979999 | 1.5198291E-03 | 1.897203E-04 | -2.2080544E-04 | 2.9203453E-05 | -8.524319E-06 | 5.0776942E-06 | -9.3767813E-07 | 3.1920514E-09 | 1.8896795E-08 | -2.5908547E-09 | 1.4991103E-10 | -1.7533672E-12 | -1.6260314E-13 | 0 |
| 14 | -0.13631861 | -5.369659E-07 | 0 | -4.2140008E-07 | 0 | 1.9049099E-08 | 0 | 5.2874523E-10 | 0 | 1.8003018E-11 | 0 | 2.4642133E-13 | 0 | -1.1639331E-14 | -6.0123325E-16 |
| 15 | 0.2015365 | 8.7628554E-05 | 0 | 4.2717282E-07 | 0 | -5.5860605E-08 | 0 | 6.1771113E-10 | 0 | 2.8037465E-10 | 0 | 1.12146E-12 | 0 | -3.376248E-13 | 2.0922875E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.595 |  | 0.0297 | printed | lens table in text.md |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -1 | 1/m | 0.1 | printed | lens table in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.595 |  | 0.0297 | printed | lens table in text.md |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | 2 | 1/m | 0.1 | printed | lens table in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.595 |  | 0.0297 | printed | lens table in text.md |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | -4 | 1/m | 0.1 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are the settings for the sight of the user.
- The two glass blocks are the half prism that mixes in the picture of a display; they are drawn
  straight.
- The stop is the pupil of the eye. The patent prints an apparent field of 29.2 degrees: the eye
  sees a circle this wide.
- Calculated, the light leaves with a convergence of -1 to -4 dioptres (1/m; negative: as from a
  picture in front of the eye) and the angular magnification is 0.599 to 0.603. One wrong radius
  would change that by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
