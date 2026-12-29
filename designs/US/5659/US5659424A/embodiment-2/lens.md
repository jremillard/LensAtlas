# Projection television lens with liquid cooling, 70.4 mm F/1, embodiment 2

- lens: US5659424A/embodiment-2
- source: US5659424A
- example: Embodiment 2, Table 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.0
- half_field_deg: 38.0
- wavelength_um: 0.545
- reading: AI

## Description

A lens that throws the picture of a small cathode ray tube on the screen of a rear projection
television, by Hitachi. One glass lens does most of the work, the others are plastic with aspheres.
The last lens touches the liquid that cools the tube, so there is no air between them. Wide angle,
for a set only about 40 cm deep.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 545 nm (green), the design wavelength.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 588 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.876 | 7.282 | 1.49345 | asphere |
| 2 | 251.06 | 10.23 | air | asphere |
| 3 | -251.82 | 8.084 | 1.493453 | asphere |
| 4 | -244.57 | 4.635 | air | asphere |
| 5 | 67.891 | 18.1 | 1.62293 |  |
| 6 | -316.35 | 9.771 | air |  |
| 7 | -35642 | 7.425 | 1.49345 | asphere |
| 8 | -146.44 | 26.981 | air | asphere |
| 9 | -45.109 | 3.15 | 1.49345 | asphere |
| 10 | -45.5 | 10 | 1.44712 | cooling liquid |
| 11 | infinity | 14.6 | 1.53994 | face plate of the tube |
| 12 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.2725868 | -2.4404981E-06 | -1.7366719E-09 | 1.5001854E-12 | -3.0520418E-16 |
| 2 | 29.030853 | -1.836067E-06 | 2.1386692E-09 | -7.9057453E-13 | 1.6684241E-16 |
| 3 | 43.015442 | 5.1613315E-06 | 2.0440516E-09 | -2.1879555E-12 | 6.5559418E-16 |
| 4 | 40.381317 | 4.0313971E-06 | -1.8653639E-09 | 7.5242389E-13 | -7.9128018E-17 |
| 7 | 0 | 4.7849312E-07 | 2.4705806E-09 | -6.4515201E-13 | -1.1252039E-15 |
| 8 | 13.548097 | 2.859626E-06 | 2.6407294E-09 | 6.0221403E-13 | -1.3054235E-15 |
| 9 | 0.41640073 | -3.8152093E-06 | 3.0102014E-09 | -1.6538455E-12 | 7.6357627E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_1 | focal length of the whole lens over that of lens 1 |  | 0.29 |  | 0.006 | printed | text |
| ratio_3 | focal length of the whole lens over that of lens 3 |  | 0.771 |  | 0.006 | printed | text |
| ratio_4 | focal length of the whole lens over that of lens 4 |  | 0.236 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 12, with air behind it.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.02 in front of it.
- Other patents of the family (US5933280A, US6130786A) print the same tables. All were compared, and
  where one had a misprint the number of the others was taken.
- Wavelength: the text says that the indices are for the design wavelength 545 nm.
- Power of the lenses relative to the whole lens, printed and calculated: lens 1 0.29 and 0.290,
  lens 2 0.006 and 0.006, lens 3 0.771 and 0.771, lens 4 0.236 and 0.236.
- The patent does not print the focal length; the table gives 70.42.
- Not listed: embodiments 1 and 5. In all patents of the family their aspheres have more than one
  wrong number (for example surface 9 of embodiment 5 repeats surface 1), and the light does not
  come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
- F-number and field: the text gives F/1.0 and a half field of 38 degrees for all embodiments
  together.
