# Lens for visible and infrared light, 5 elements, 5.07 mm, f/1.8

- lens: US10809493B2/table-5
- source: US10809493B2
- example: Tables 5 and 6 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.07
- f_number: 1.8
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed lens for surveillance cameras by Rays Optics that keeps its focus from visible to infrared
light, with five lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.763 | 2.433 | 1.590 / 61.050 | asphere |
| 2 | 4.958 | 2.688 | air | asphere |
| 3 | -13.687 | 4 | 1.814 / 40.290 | asphere |
| 4 | -5.319 | 0.267 | air | asphere |
| 5 | 6.222 | 2.454 | 1.459 / 90.268 |  |
| 6 | -6.309 | 0.05 | air |  |
| 7 | infinity | 0.026 | air | stop |
| 8 | 16.942 | 0.5 | 1.943 / 18.895 |  |
| 9 | 5.566 | 1.984 | air |  |
| 10 | 5.684 | 3.216 | 1.596 / 68.533 |  |
| 11 | 93.386 | 2.04 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.101E-01 | -1.678E-03 | -1.777E-03 | 8.932E-04 | 7.335E-05 | -4.785E-04 | 1.371E-04 | -1.021E-05 | -1.241E-07 |
| 2 | 0 | 2.119E-01 | 9.398E-03 | -3.472E-02 | 4.547E-02 | -2.779E-02 | 1.693E-03 | 4.555E-03 | -1.825E-03 | 2.282E-04 |
| 3 | 0 | 0 | 0 | -2.43E-03 | 0 | -1.219E-04 | 0 | -3.546E-05 | 0 | 4.997E-06 |
| 4 | 0 | 0 | 0 | 6.811E-04 | 0 | -3.339E-05 | 0 | 6.016E-06 | 0 | -3.031E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.07 | mm | 0.0203 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
