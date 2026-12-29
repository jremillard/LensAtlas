# Projection television lens with liquid cooling, 75.6 mm F/1, embodiment 4

- lens: US5659424A/embodiment-4
- source: US5659424A
- example: Embodiment 4, Table 4, in text.md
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

- Object at a distance of 809 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.994 | 6.5 | 1.49345 | asphere |
| 2 | 296.4 | 11.964 | air | asphere |
| 3 | -237.41 | 8.3 | 1.49345 | asphere |
| 4 | -236.94 | 3.24 | air | asphere |
| 5 | 71.457 | 18.2 | 1.62293 |  |
| 6 | -366.49 | 13.269 | air |  |
| 7 | 10068 | 7.5 | 1.49345 | asphere |
| 8 | -129.49 | 26.313 | air | asphere |
| 9 | -44.326 | 3.2 | 1.49345 | asphere |
| 10 | -41.14 | 11.45 | 1.44712 | cooling liquid |
| 11 | infinity | 14.6 | 1.56245 | face plate of the tube |
| 12 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -21.590454 | -3.9275096E-07 | -1.9732826E-09 | 1.0847998E-12 | -1.6587171E-16 |
| 2 | -30.8508 | -1.4026546E-06 | 2.3379052E-09 | -1.2029613E-12 | 2.9100558E-16 |
| 3 | 25.668274 | 4.967138E-06 | 6.5457773E-10 | -9.6988043E-13 | 2.5611862E-16 |
| 4 | 25.040192 | 3.5201419E-06 | -1.528456E-09 | 6.3741287E-13 | -9.8974974E-17 |
| 7 | 54958.965 | -5.391442E-07 | 5.3445137E-10 | 4.4013578E-13 | -5.1495707E-16 |
| 8 | 10.999846 | 1.0463E-06 | 1.9118889E-09 | -4.7345727E-13 | 2.0723507E-16 |
| 9 | 0.34606212 | -3.3012948E-06 | 3.2903176E-09 | -2.5726114E-12 | 9.4675731E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_1 | focal length of the whole lens over that of lens 1 |  | 0.27 |  | 0.006 | printed | text |
| ratio_3 | focal length of the whole lens over that of lens 3 |  | 0.775 |  | 0.006 | printed | text |
| ratio_4 | focal length of the whole lens over that of lens 4 |  | 0.292 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 12, with air behind it.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.06 in front of it.
- Other patents of the family (US5933280A, US6130786A) print the same tables. All were compared, and
  where one had a misprint the number of the others was taken.
- Wavelength: the text says that the indices are for the design wavelength 545 nm.
- Power of the lenses relative to the whole lens, printed and calculated: lens 1 0.27 and 0.270,
  lens 2 0.021 and 0.002, lens 3 0.775 and 0.775, lens 4 0.292 and 0.292.
- The patent does not print the focal length; the table gives 75.61.
- Not listed: embodiments 1 and 5. In all patents of the family their aspheres have more than one
  wrong number (for example surface 9 of embodiment 5 repeats surface 1), and the light does not
  come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
- F-number and field: the text gives F/1.0 and a half field of 38 degrees for all embodiments
  together.
