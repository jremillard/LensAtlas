# Endoscope objective, 0.82 mm F/2.89, 119 degrees

- lens: US5530591A/embodiment-3
- source: US5530591A
- example: Embodiment 3, table 3, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.83
- f_number: 2.89
- half_field_deg: 59.6
- magnification: -0.081
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope, by Asahi Kogaku (Pentax). One negative lens
with a flat front stands before the stop, and two positive groups follow. The glass of the first
lens is chosen so that the picture has little color at its edge. From the patent "Objective lens for
endoscope".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 9.92 from surface 1.
- Stop: surface 3.
- F-number 2.89 (focal length divided by entrance pupil diameter).
- Half field: 59.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.88300 / 40.8 |  |
| 2 | 0.749 | 0.07 | air |  |
| 3 | infinity | 0.03 | air | stop |
| 4 | infinity | 1.08 | 1.72916 / 54.7 |  |
| 5 | -0.791 | 0.05 | air |  |
| 6 | 1.785 | 1.07 | 1.69100 / 54.8 |  |
| 7 | -0.938 | 0.3 | 1.92286 / 21.3 |  |
| 8 | -3.591 | 0.81 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.83 | mm | 0.006 | printed | head of the table |
| magnification | magnification |  | -0.081 |  | 0.001 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated from the magnification.
- The printed back focal length is 0.81 mm. The paraxial picture lies 0.805 mm behind the last
  surface.
- The indexes of the first lens at the g, F and C lines are printed too: 1.91049, 1.89822, 1.87656.
- US5724190A of the same company has the same nine lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
