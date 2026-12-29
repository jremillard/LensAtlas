# Projection television lens with liquid cooling, 76.0 mm F/1, embodiment 9

- lens: US5659424A/embodiment-9
- source: US5659424A
- example: Embodiment 9, Table 9, in text.md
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

- Object at a distance of 617.4 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.97 | 7.646 | 1.49345 | asphere |
| 2 | 283.47 | 13.533 | air | asphere |
| 3 | -314.78 | 8.488 | 1.49345 | asphere |
| 4 | -237.28 | 4.679 | air | asphere |
| 5 | 78.32 | 18.795 | 1.62293 |  |
| 6 | -401.13 | 11.295 | air |  |
| 7 | 30632 | 7.796 | 1.49345 | asphere |
| 8 | -131.89 | 27.913 | air | asphere |
| 9 | -43.143 | 3.308 | 1.49345 | asphere |
| 10 | -44.1 | 11.755 | 1.44712 | cooling liquid |
| 11 | infinity | 14.6 | 1.53994 | face plate of the tube |
| 12 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.5979925 | -2.1381782E-06 | -4.9515851E-10 | 2.6862269E-13 | -6.537056E-17 |
| 2 | 40.544785 | -4.7029184E-07 | 7.0332142E-10 | 2.7193935E-13 | -1.4506692E-16 |
| 3 | 56.296482 | 3.5251809E-06 | 8.6704523E-10 | -6.8652805E-13 | 1.977177E-16 |
| 4 | 31.242444 | 2.4544611E-06 | -7.246064E-10 | -1.1143432E-14 | 1.2784107E-16 |
| 7 | 0 | 4.2986738E-07 | 8.2718632E-10 | 6.8347097E-13 | -1.2106475E-15 |
| 8 | 9.731872 | 2.1979082E-06 | 1.5898124E-09 | 6.4786085E-13 | -1.0087872E-15 |
| 9 | 0.16759264 | -2.4049541E-06 | 3.84507E-10 | -2.5788408E-13 | 1.0309022E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_1 | focal length of the whole lens over that of lens 1 |  | 0.313 |  | 0.006 | printed | text |
| ratio_3 | focal length of the whole lens over that of lens 3 |  | 0.711 |  | 0.006 | printed | text |
| ratio_4 | focal length of the whole lens over that of lens 4 |  | 0.285 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 12, with air behind it.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.01 behind it.
- Other patents of the family (US5933280A, US6130786A) print the same tables. All were compared, and
  where one had a misprint the number of the others was taken.
- Wavelength: the text says that the indices are for the design wavelength 545 nm.
- Power of the lenses relative to the whole lens, printed and calculated: lens 1 0.313 and 0.313,
  lens 2 0.043 and 0.040, lens 3 0.711 and 0.711, lens 4 0.285 and 0.285.
- The patent does not print the focal length; the table gives 75.96.
- Not listed: embodiments 1 and 5. In all patents of the family their aspheres have more than one
  wrong number (for example surface 9 of embodiment 5 repeats surface 1), and the light does not
  come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
- F-number and field: the text gives F/1.0 and a half field of 38 degrees for all embodiments
  together.
