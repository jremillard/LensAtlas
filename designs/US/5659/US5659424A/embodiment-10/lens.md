# Projection television lens with liquid cooling, 74.1 mm F/1, embodiment 10

- lens: US5659424A/embodiment-10
- source: US5659424A
- example: Embodiment 10, Table 10, in text.md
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

- Object at a distance of 810 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.639 | 6.5 | 1.49345 | asphere |
| 2 | 235.18 | 9.912 | air | asphere |
| 3 | -242.49 | 8.3 | 1.49345 | asphere |
| 4 | -218.53 | 4.39 | air | asphere |
| 5 | 75.129 | 18.2 | 1.62293 |  |
| 6 | -353.11 | 11.911 | air |  |
| 7 | 10068 | 7.5 | 1.49345 | asphere |
| 8 | -129.38 | 25.713 | air | asphere |
| 9 | -43.451 | 3.2 | 1.49345 | asphere |
| 10 | -41.14 | 11.45 | 1.44712 | cooling liquid |
| 11 | infinity | 14.6 | 1.56245 | face plate of the tube |
| 12 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -25.098755 | 1.8779983E-06 | -4.8442637E-09 | 2.3925003E-12 | -3.7995505E-16 |
| 2 | -60.475266 | -5.85156957E-07 | 2.1551496E-09 | -1.3231222E-12 | 3.509626E-16 |
| 3 | 37.956238 | 4.4463895E-06 | 1.895893E-09 | -1.8155148E-12 | 5.2114316E-16 |
| 4 | 30.387604 | 3.0537194E-06 | -1.6535586E-09 | 7.8262429E-13 | -6.56729E-17 |
| 7 | 54958.965 | -7.9890435E-07 | 1.3147741E-09 | -4.1019017E-13 | -2.0221916E-16 |
| 8 | 8.4764881 | 9.83262E-07 | 1.5000885E-09 | 9.5905163E-14 | -2.7684277E-16 |
| 9 | 0.27006888 | -3.1405807E-06 | 1.7647586E-09 | -1.1159979E-12 | 3.5633469E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_34 | focal length of lens 4 over that of lens 3 | calculated from the printed powers 0.704 and 0.275 | 2.56 |  | 0.03 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 12, with air behind it.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.82 in front of it.
- Other patents of the family (US5933280A, US6130786A) print the same tables. All were compared, and
  where one had a misprint the number of the others was taken.
- Wavelength: the text says that the indices are for the design wavelength 545 nm.
- Power of the lenses relative to the whole lens, printed and calculated: lens 1 0.296 and 0.308,
  lens 2 0.018 and 0.018, lens 3 0.704 and 0.733, lens 4 0.275 and 0.286.
- The printed powers are all 4 % lower than calculated, as if for a focal length of 71.2 and not
  74.1. Their ratios fit.
- The patent does not print the focal length; the table gives 74.14.
- Not listed: embodiments 1 and 5. In all patents of the family their aspheres have more than one
  wrong number (for example surface 9 of embodiment 5 repeats surface 1), and the light does not
  come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
- F-number and field: the text gives F/1.0 and a half field of 38 degrees for all embodiments
  together.
