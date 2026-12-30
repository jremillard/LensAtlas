# Infrared lens, 4 elements, 2.55 mm, f/1.87

- lens: US10564393B2/embodiment-4
- source: US10564393B2
- example: Embodiment 4, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.55
- f_number: 1.87
- half_field_deg: 45.65
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.55 mm at f/1.87, with a
half field of 45.65 degrees.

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
- Half field: 45.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.17 | 0.43 | 1.6127 / 24 | asphere |
| 3 | 10.914 | 0.056 | air | asphere |
| 4 | infinity | 0.489 | air | stop |
| 5 | 32.816 | 0.305 | 1.6127 / 24 | asphere |
| 6 | 6.774 | 0.262 | air | asphere |
| 7 | -2.234 | 0.691 | 1.6127 / 24 | asphere |
| 8 | -0.782 | 0.022 | air | asphere |
| 9 | 1.203 | 0.375 | 1.6127 / 24 | asphere |
| 10 | 0.595 | 0.676 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.4 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -15.895 | 1.2244E-01 | 1.392E-03 | -7.8975E-01 | 1.9307E+00 | -2.2538E+00 | 9.7761E-01 |
| 3 | 133.29 | -6.8686E-02 | -1.7972E-01 | 2.5174E-01 | 5.6603E-03 | -1.3463E+00 | 1.5373E+00 |
| 5 | 898.32 | -2.8479E-01 | -2.345E-01 | 3.9083E-02 | 3.9625E-01 | -1.571E+00 | 9.2492E-01 |
| 6 | -52.962 | -1.0908E-01 | -2.2483E-01 | 3.3456E-01 | -5.3176E-01 | 2.7576E-01 | -6.0225E-02 |
| 7 | -1.2578 | 3.1454E-01 | -8.2832E-01 | 1.5941E+00 | -1.8204E+00 | 1.033E+00 | -2.3056E-01 |
| 8 | -3.7344 | -1.7236E-01 | 9.8428E-02 | -1.6756E-01 | 2.8909E-01 | -1.7648E-01 | 3.6051E-02 |
| 9 | -1.2814 | -3.4575E-01 | 1.8045E-01 | -6.1504E-02 | 1.2582E-02 | -1.358E-03 | 5.911E-05 |
| 10 | -3.6924 | -1.2059E-01 | 5.0285E-02 | -1.4408E-02 | 1.9453E-03 | -6.9597E-05 | -6.0275E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.55 | mm | 0.0153 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.636), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6127 in place of
  1.636. The plastics with these numbers have about such indices near 0.94 µm. The lens is written
  with these calculated indices; the index of the filter plate is the printed one.
- The table prints two numbers for the space behind the stop, 0.416 in all embodiments and 0.489 mm.
  The second one is taken: with it the focal length and the image distance come out as printed in
  all embodiments, with the first one they do not.
- The table was read by an AI from the text of the patent and traced before it was taken.
