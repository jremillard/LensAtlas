# Projection television lens with liquid cooling, 90.28 mm F/1, lens 6

- lens: US5946142A/lens-6
- source: US5946142A
- example: Table 6, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.28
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
| 1 | 115.67 | 8.874 | 1.49334/57.9 | asphere |
| 2 | 335.03 | 17.162 | air | asphere |
| 3 | -1054.4 | 9.2 | 1.49334/57.9 | asphere |
| 4 | -261.89 | 5.8105 | air | asphere |
| 5 | 71.717 | 22.7 | 1.59137/61.25 |  |
| 6 | -325.88 | 2.267 | air |  |
| 7 | -290.07 | 4 | 1.58890/30.30 | asphere |
| 8 | 5000 | 9.3 | air | asphere |
| 9 | 928.7 | 8.4 | 1.49334/57.9 | asphere |
| 10 | -336.67 | 30.189 | air | asphere |
| 11 | -54.636 | 3.405 | 1.49334/57.9 | asphere |
| 12 | -58 | 11.49 | 1.44704 | cooling liquid |
| 13 | infinity | 14.1 | 1.56232 | face plate of the tube |
| 14 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -14.89825 | -7.47696E-07 | -7.73792E-10 | 3.4488E-13 | -3.75545E-17 |
| 2 | 5.5688664 | -1.09894E-06 | 5.28791E-10 | -2.05281E-13 | 4.66837E-17 |
| 3 | -2316.3117 | 2.5445E-06 | 5.62992E-10 | -3.61632E-13 | 5.4432E-17 |
| 4 | 11.690594 | 1.79735E-06 | 4.46261E-11 | -1.10792E-13 | 6.60349E-18 |
| 7 | 22.120667 | -5.4563E-07 | -1.2545E-10 | 1.70354E-14 | -1.41437E-17 |
| 8 | -719.5589 | -1.28076E-06 | 1.68255E-10 | -1.91393E-13 | 3.00716E-17 |
| 9 | -15.3 | -4.49218E-07 | 1.60071E-09 | -1.19463E-12 | -5.83877E-17 |
| 10 | 0 | 1.58758E-06 | 2.05251E-09 | -9.15005E-13 | 5E-17 |
| 11 | -0.5923559 | -1.9195E-06 | 1.26443E-09 | -7.45525E-13 | 2.90386E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.28 | mm | 0.361 | printed | table header and Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 14. The printed focal length counts it as a
  surface with air behind it, so the table is given that way here too.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.46 behind it.
- Other patents of the family (US6046860A, US6243211B1, US6396641B2, US6624950B2, US6801366B2) print
  the same tables. All were compared, and where one had a misprint the number of the others was
  taken.
- Wavelength: the indices are those of green light (acrylic glass 1.49334); the text says only that
  green is the main color.
- Tables 12 to 15 print how far surfaces 1, 8, 10 and 11 depart from a plane near the edge. The
  aspheres here give the same numbers to 0.001.
- The light was followed up to a numerical aperture of 0.41 at the phosphor. The outermost rays of
  the printed F-number miss the focus in some of the ten lenses; the patent does not say how large
  the lenses are.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text gives a half field of 36 degrees for all embodiments, with a picture of 5.33
  inches on the tube and 60 inches on the screen.
