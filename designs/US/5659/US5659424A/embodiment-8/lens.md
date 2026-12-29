# Projection television lens with liquid cooling, 73.7 mm F/1, embodiment 8

- lens: US5659424A/embodiment-8
- source: US5659424A
- example: Embodiment 8, Table 8, in text.md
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
| 1 | 82.857 | 6.5 | 1.49345 | asphere |
| 2 | 275.55 | 9.704 | air | asphere |
| 3 | -254.92 | 8.3 | 1.49345 | asphere |
| 4 | -218.77 | 4.827 | air | asphere |
| 5 | 75.405 | 18.2 | 1.62293 |  |
| 6 | -363.71 | 11.866 | air |  |
| 7 | 10068 | 7.5 | 1.49345 | asphere |
| 8 | -129.38 | 25.713 | air | asphere |
| 9 | -43.451 | 3.2 | 1.49345 | asphere |
| 10 | -41.14 | 11.45 | 1.44712 | cooling liquid |
| 11 | infinity | 14.6 | 1.56245 | face plate of the tube |
| 12 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -33.134079 | 2.306544E-06 | -4.8519126E-09 | 2.2268324E-12 | -3.2979482E-16 |
| 2 | -39.465469 | -4.5130975E-07 | 2.6817313E-09 | -1.8943102E-12 | 4.9858498E-16 |
| 3 | 41.9505 | 4.7514313E-06 | 1.6092752E-09 | -1.7815775E-12 | 5.6064306E-16 |
| 4 | 30.373367 | 3.0910332E-06 | -1.8057928E-09 | 8.2338568E-13 | -2.4973244E-17 |
| 7 | 54958.965 | -7.9890435E-07 | 1.3147741E-09 | -4.1019017E-13 | -2.0221916E-16 |
| 8 | 8.4764881 | 9.83262E-07 | 1.5000885E-09 | 9.5905163E-14 | -2.7684277E-16 |
| 9 | 0.27006888 | -3.1405807E-06 | 1.7647586E-09 | -1.1159979E-12 | 3.5633469E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_1 | focal length of the whole lens over that of lens 1 |  | 0.31 |  | 0.006 | printed | text |
| ratio_3 | focal length of the whole lens over that of lens 3 |  | 0.723 |  | 0.006 | printed | text |
| ratio_4 | focal length of the whole lens over that of lens 4 |  | 0.285 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 12, with air behind it.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 1.34 in front of it.
- Other patents of the family (US5933280A, US6130786A) print the same tables. All were compared, and
  where one had a misprint the number of the others was taken.
- Wavelength: the text says that the indices are for the design wavelength 545 nm.
- Power of the lenses relative to the whole lens, printed and calculated: lens 1 0.31 and 0.310,
  lens 2 0.025 and 0.025, lens 3 0.723 and 0.723, lens 4 0.285 and 0.285.
- The patent does not print the focal length; the table gives 73.71.
- Not listed: embodiments 1 and 5. In all patents of the family their aspheres have more than one
  wrong number (for example surface 9 of embodiment 5 repeats surface 1), and the light does not
  come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
- F-number and field: the text gives F/1.0 and a half field of 38 degrees for all embodiments
  together.
