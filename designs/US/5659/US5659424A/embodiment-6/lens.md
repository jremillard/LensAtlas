# Projection television lens with liquid cooling, 74.0 mm F/1, embodiment 6

- lens: US5659424A/embodiment-6
- source: US5659424A
- example: Embodiment 6, Table 6, in text.md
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

- Object at a distance of 590 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.46 | 6.7 | 1.49345 | asphere |
| 2 | 259.36 | 12.3 | air | asphere |
| 3 | -238.58 | 8.5 | 1.49345 | asphere |
| 4 | -242.54 | 3.3 | air | asphere |
| 5 | 69.96 | 18.6 | 1.62293 |  |
| 6 | -288.88 | 12.2 | air |  |
| 7 | 30632 | 7.7 | 1.49345 | asphere |
| 8 | -136.39 | 28.272 | air | asphere |
| 9 | -43.43 | 3.308 | 1.49345 | asphere |
| 10 | -43 | 11.755 | 1.44712 | cooling liquid |
| 11 | infinity | 14.6 | 1.53994 | face plate of the tube |
| 12 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -14.876297 | -1.3205818E-06 | -1.8913728E-09 | 1.13861E-12 | -1.7400358E-16 |
| 2 | -4.7380619 | -1.8815681E-06 | 1.9958337E-09 | -1.0617661E-12 | 2.6891538E-16 |
| 3 | 26.095169 | 4.9318687E-06 | 7.4376705E-10 | -8.2853803E-13 | 1.829708E-16 |
| 4 | 1.75313 | 3.3674842E-06 | -1.3273944E-09 | 8.077413E-13 | -2.2436675E-16 |
| 7 | 0 | -5.3226518E-07 | 5.3652616E-10 | 4.2012092E-13 | -4.4079023E-16 |
| 8 | 12.241011 | 1.026091E-06 | 1.831201E-09 | -3.9976627E-13 | 2.1427341E-16 |
| 9 | 0.27348614 | -2.9824751E-06 | 2.4471729E-10 | -1.9442451E-13 | 9.6304491E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_3 | focal length of the whole lens over that of lens 3 |  | 0.802 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 12, with air behind it.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.39 behind it.
- Other patents of the family (US5933280A, US6130786A) print the same tables. All were compared, and
  where one had a misprint the number of the others was taken.
- Wavelength: the text says that the indices are for the design wavelength 545 nm.
- Misprint: A6 of surface 8 (AF) is printed 1.831201 x 10^-10. With 10^-9, as embodiment 5 prints
  for the same surface, the blur is 100 times smaller.
- Power of the lenses relative to the whole lens, printed and calculated: lens 1 0.23 and 0.241,
  lens 2 0.0007 and -0.001, lens 3 0.802 and 0.802, lens 4 0.281 and 0.269.
- The patent does not print the focal length; the table gives 73.99.
- Not listed: embodiments 1 and 5. In all patents of the family their aspheres have more than one
  wrong number (for example surface 9 of embodiment 5 repeats surface 1), and the light does not
  come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
- F-number and field: the text gives F/1.0 and a half field of 38 degrees for all embodiments
  together.
