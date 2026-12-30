# Infrared lens, 4 elements, 2.51 mm, f/1.96

- lens: US10564393B2/embodiment-3
- source: US10564393B2
- example: Embodiment 3, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.51
- f_number: 1.96
- half_field_deg: 47.7
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.51 mm at f/1.96, with a
half field of 47.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.763 | 0.401 | 1.6127 / 24 | asphere |
| 3 | 3.831 | 0.076 | air | asphere |
| 4 | infinity | 0.414 | air | stop |
| 5 | -12.829 | 0.428 | 1.6127 / 24 | asphere |
| 6 | -5.613 | 0.264 | air | asphere |
| 7 | -1.548 | 0.738 | 1.6127 / 24 | asphere |
| 8 | -0.801 | 0.032 | air | asphere |
| 9 | 1.483 | 0.443 | 1.6127 / 24 | asphere |
| 10 | 0.717 | 0.64 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.4 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.9509 | 4.7657E-02 | 4.4791E-02 | -3.1528E-01 | 9.2014E-01 | -1.3879E+00 | 7.0026E-01 |
| 3 | -52.504 | 1.1408E-01 | -4.1206E-01 | 1.3008E+00 | -3.2604E+00 | 2.8459E+00 | 5.9787E-02 |
| 5 | -125.44 | -2.3122E-01 | -1.7162E-01 | 5.7875E-02 | -1.6347E+00 | 3.13E+00 | -3.8885E+00 |
| 6 | -4.8591 | -1.7096E-01 | 5.36E-02 | -4.5947E-01 | 7.6499E-01 | -7.359E-01 | 2.8817E-01 |
| 7 | 0.43595 | 3.7854E-02 | -8.5938E-02 | -1.0363E-01 | 5.887E-01 | -4.7059E-01 | 1.1763E-01 |
| 8 | -1.0344 | 1.8177E-01 | -2.6281E-01 | 1.3545E-01 | -5.1831E-03 | 1.0104E-02 | -7.0154E-03 |
| 9 | -13.202 | 4.1167E-02 | -2.1205E-01 | 2.1059E-01 | -1.0511E-01 | 2.5769E-02 | -2.463E-03 |
| 10 | -4.2385 | -8.0619E-02 | 1.2802E-02 | 8.2684E-03 | -5.7591E-03 | 1.2536E-03 | -9.4439E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.51 | mm | 0.01506 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.636), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6127 in place of
  1.636. The plastics with these numbers have about such indices near 0.94 µm. The lens is written
  with these calculated indices; the index of the filter plate is the printed one.
- The table prints two numbers for the space behind the stop, 0.416 in all embodiments and 0.414 mm.
  The second one is taken: with it the focal length and the image distance come out as printed in
  all embodiments, with the first one they do not.
- The table was read by an AI from the text of the patent and traced before it was taken.
