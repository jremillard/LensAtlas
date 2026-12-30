# Coupling lens and objective for optical discs, NA 0.85, 405 nm

- lens: US6512640B2/example-27
- source: US6512640B2
- example: Example 27 in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.2411
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

The optics of an optical disc player by Konica: a coupling lens (two cemented lenses, the last face
aspheric) and an objective with a very large aperture for a cover layer of 0.1 mm. The coupling lens
corrects the color error of the objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.531 from surface 1.
- Stop: surface 4, diameter 2.71.
- Aperture: 2.71 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.0466 | 0.8 | 2.34749 / 16.6 | coupling lens |
| 2 | 1.55601 | 2 | 1.71548 / 53.3 | coupling lens |
| 3 | -1.99414 | 5 | air | asphere |
| 4 | 2.3 | 3.65 | 2.15857 / 21.1 | objective, asphere |
| 5 | -2.73024 | 0.2 | air | asphere |
| 6 | infinity | 0.1 | 1.6195 / 30 | cover layer of the disc |
| 7 | infinity | -0.0001492 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.53298 | 3.42156E-03 | 1.33722E-03 | -4.1474E-04 | 2.5716E-04 | 0 | 0 | 0 |
| 4 | -0.456357 | 7.12833E-04 | -6.04365E-04 | 8.98662E-04 | -1.33726E-03 | 7.85181E-04 | -2.23083E-04 | 1.99958E-05 |
| 5 | -219.931 | -9.6206E-02 | -2.00434E-01 | 7.41851E-01 | -2.92121E-01 | -2.52226E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1 | 1 | 0.006 | printed | row 0.1 to 0.5 of the table of examples, two digits |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the conic constant of surface 5 is -219.931; the text has it without the minus
  sign. The same objective is example 13, with -219.93144.
- Aperture: the objective needs a diaphragm of 3 mm for its aperture of 0.85. With the printed
  coupling lens the light at the edge does not get that far: rays higher than about 2.71 mm
  (diameter) are totally reflected inside the coupling lens. So the table is used here with 2.71 mm.
- Check: the wave error on the axis is 0.003 waves (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
