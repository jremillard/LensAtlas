# Projection television lens with liquid cooling, 90.34 mm F/1, lens 7

- lens: US5946142A/lens-7
- source: US5946142A
- example: Table 7, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.34
- f_number: 1.0
- half_field_deg: 36.0
- wavelength_um: 0.545
- reading: AI

## Description

A lens that throws the picture of a small cathode ray tube on the screen of a rear projection
television, by Hitachi. One glass lens does most of the work, the others are plastic with aspheres.
The last lens touches the liquid that cools the tube, so there is no air between them.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of green light, about 545 nm, see the notes. The Abbe number is that of
  the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1050 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.56 | 8.874 | 1.49334/57.9 | asphere |
| 2 | 299.87 | 17.162 | air | asphere |
| 3 | -866.97 | 9.2 | 1.49334/57.9 | asphere |
| 4 | -239.7 | 5.0793 | air | asphere |
| 5 | 71.114 | 22.7 | 1.59137/61.25 |  |
| 6 | -378.83 | 2.737 | air |  |
| 7 | -287.97 | 4 | 1.58890/30.30 | asphere |
| 8 | 4000 | 9.3 | air | asphere |
| 9 | 613.06 | 8.4 | 1.49334/57.9 | asphere |
| 10 | -344.07 | 30.312 | air | asphere |
| 11 | -54.393 | 3.405 | 1.49334/57.9 | asphere |
| 12 | -58 | 11.49 | 1.44704 | cooling liquid |
| 13 | infinity | 14.1 | 1.56232 | face plate of the tube |
| 14 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -13.429961 | -8.40169E-07 | -7.7645E-10 | 3.51328E-13 | -3.82801E-17 |
| 2 | -3.3351539 | -1.11543E-06 | 5.31625E-10 | -2.1062E-13 | 4.81196E-17 |
| 3 | -959.82674 | 2.58831E-06 | 5.51215E-10 | -3.56294E-13 | 5.36534E-17 |
| 4 | 10.354769 | 1.80263E-06 | 7.19625E-11 | -1.18864E-13 | 7.75962E-18 |
| 7 | 22.120667 | -5.4563E-07 | -1.2545E-10 | 1.70354E-14 | -1.41437E-17 |
| 8 | -3630.1763 | -1.25638E-06 | 1.51585E-10 | -1.90122E-13 | 3.04799E-17 |
| 9 | -15.3 | -4.18973E-07 | 1.51153E-09 | -1.11826E-12 | -1.08743E-16 |
| 10 | 0 | 1.58758E-06 | 2.05251E-09 | -9.15005E-13 | 4.99999E-17 |
| 11 | 0.0354248 | -1.33128E-06 | 1.27556E-09 | -6.55222E-13 | 3.0402E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.34 | mm | 0.361 | printed | table header and Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 14. The printed focal length counts it as a
  surface with air behind it, so the table is given that way here too.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.50 behind it.
- Other patents of the family (US6046860A, US6243211B1, US6396641B2, US6624950B2, US6801366B2) print
  the same tables. All were compared, and where one had a misprint the number of the others was
  taken.
- Wavelength: the indices are those of green light (acrylic glass 1.49334); the text says only that
  green is the main color.
- Misprints: the conic constant of surface 11 is printed -0.0354248 (one patent of the family:
  -0.2354248). With +0.0354248 the asphere departs by -17.680 at a radius of 41, as Table 15 prints.
  A10 of surface 9 (AH) is printed without a minus sign; with it, as in lens 6, the blur is 15 times
  smaller.
- Tables 12 to 15 print how far surfaces 1, 8, 10 and 11 depart from a plane near the edge. The
  aspheres here give the same numbers to 0.001.
- The light was followed up to a numerical aperture of 0.41 at the phosphor. The outermost rays of
  the printed F-number miss the focus in some of the ten lenses; the patent does not say how large
  the lenses are.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text gives a half field of 36 degrees for all embodiments, with a picture of 5.33
  inches on the tube and 60 inches on the screen.
