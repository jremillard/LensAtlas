# Objective for a stereo endoscope, 2.36 mm, f/2.94, 80 degrees, visible and infrared

- lens: US10386626B2/table-1a
- source: US10386626B2
- example: Table 1A in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.36
- f_number: 2.9412
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

Tiny objective for an endoscope that sees in visible and near infrared light. By NIKON CORPORATION,
from the patent "Non-telecentric multispectral stereoscopic endoscope objective". Two of them side
by side give a picture in depth.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter 0.8024.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.1997 | 0.2 | 1.8866 / 35 | element 1 |
| 2 | 1.5174308112 | 0.8234 | air | asphere |
| 3 | -32.9231 | 0.2 | 1.5924 / 68.3 | element 2 |
| 4 | 3.4946 | 0.1549 | air |  |
| 5 | 2.1633 | 1.2998 | 1.81 / 41 | element 3 |
| 6 | 5.4413 | 1.0259 | 2.0017 / 20.6 | element 4 |
| 7 | 6.1577003058 | 0.4489 | air | asphere |
| 8 | infinity | 0.0708 | air | stop |
| 9 | 2.37 | 0.2 | 1.8506 / 41.6 | element 5 |
| 10 | 1.532 | 1.6604 | 1.5924 / 68.3 | element 6 |
| 11 | -2.3902 | 0.1 | air |  |
| 12 | 4.2639 | 1.6624 | 1.4588 / 90 | element 7 |
| 13 | -1.5713 | 0.2 | 1.7143 / 38.9 | element 8 |
| 14 | 38.2137 | 1.4227 | air |  |
| 15 | -2.7350888154 | 0.383 | 1.772 / 50 | element 9, asphere |
| 16 | -3.3581 | 0.5 | air |  |
| 17 | infinity | 0.1 | 1.4585 / 67.8 | cover glass |
| 18 | infinity | 0.2514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.11571E-03 | -1.69659E-02 | 1.06248E-02 | -4.87109E-03 |
| 7 | 0 | 2.8874E-02 | 9.77809E-03 | -1.42912E-04 | 6.72231E-03 |
| 15 | 0 | -3.46977E-02 | -4.08369E-03 | -9.26952E-04 | -4.32918E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 546 nm, infinity | 2.36 | mm | 0.01 | printed | Table 1A in text.md |
| bf0 | paraxial focus from the last surface, object at infinity | at 546 nm | 0.143 | mm | 0.005 | printed | Table 1A in text.md |
| m | magnification | object 50 in front of surface 1, printed without sign | 0.047 |  | 0.0002 | printed | Table 1A in text.md |
| h | height of the image | half field 40 degrees | 2.0247 | mm | 0.02 | printed | Table 1A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are for the d line; the printed results are for 546 nm. With the dispersion from the
  Abbe numbers all follow: f 2.3602 (printed 2.3600), focus 0.1431 (0.1430), image for 50 mm at
  0.2541 (0.2540), magnification 0.04703 (0.0470), image height 2.022 (2.0247, paraxial).
- At the d line f is 2.3625 and the image lies at 0.2572.
- The aspheric radii are 1 divided by the printed curvatures 0.65900863, 0.16239829 and -0.36561884.
- The table was read by an AI from the text of the patent and traced before it was taken.
