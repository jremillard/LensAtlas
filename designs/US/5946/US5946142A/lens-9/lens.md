# Projection television lens with liquid cooling, 90.33 mm F/1, lens 9

- lens: US5946142A/lens-9
- source: US5946142A
- example: Table 9, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.33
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
| 1 | 109.78 | 8.874 | 1.49334/57.9 | asphere |
| 2 | 386.22 | 16.778 | air | asphere |
| 3 | -562.36 | 9.2 | 1.49334/57.9 | asphere |
| 4 | -339.15 | 10.013 | air | asphere |
| 5 | 76.594 | 22.3 | 1.59137/61.25 |  |
| 6 | -235 | 2.08 | air |  |
| 7 | -270 | 4 | 1.58890/30.30 | asphere |
| 8 | -450 | 10.3 | air | asphere |
| 9 | 18535 | 8.4 | 1.49334/57.9 | asphere |
| 10 | -400 | 29.5 | air | asphere |
| 11 | -55.499 | 3.405 | 1.49334/57.9 | asphere |
| 12 | -58 | 11.49 | 1.44704 | cooling liquid |
| 13 | infinity | 14.1 | 1.56232 | face plate of the tube |
| 14 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -14.205306 | -3.77711E-07 | -6.80543E-10 | 2.76889E-13 | -2.92638E-17 |
| 2 | 1.5 | -9.3963E-07 | 5.48052E-10 | -1.69877E-13 | 3.37537E-17 |
| 3 | 8 | 2.5007E-06 | 4.3075E-10 | -2.98735E-13 | 5.40955E-17 |
| 4 | 8.4 | 1.94248E-06 | -1.45666E-10 | -7.76624E-15 | 3.9663E-18 |
| 7 | 0 | -1.11617E-07 | -2.69651E-11 | -1.97791E-15 | -1.56427E-17 |
| 8 | 0 | -5.02307E-07 | 3.06274E-10 | -1.28546E-13 | -1.80677E-19 |
| 9 | -15.3 | 2.76587E-08 | 2.13667E-09 | -1.35824E-12 | 1.19636E-16 |
| 10 | 0 | 1.58758E-06 | 2.05251E-09 | -9.15005E-13 | 5E-17 |
| 11 | 0 | -1.62935E-06 | 1.40012E-09 | -7.34993E-13 | 2.07431E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.33 | mm | 0.361 | printed | table header and Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 14. The printed focal length counts it as a
  surface with air behind it, so the table is given that way here too.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.03 in front of it.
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
