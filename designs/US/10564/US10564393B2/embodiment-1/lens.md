# Infrared lens, 4 elements, 2.52 mm, f/1.94

- lens: US10564393B2/embodiment-1
- source: US10564393B2
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.52
- f_number: 1.94
- half_field_deg: 45.7
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.52 mm at f/1.94, with a
half field of 45.7 degrees.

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
- Half field: 45.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.769 | 0.381 | 1.6127 / 24 | asphere |
| 3 | 3.934 | 0.081 | air | asphere |
| 4 | infinity | 0.418 | air | stop |
| 5 | -9.761 | 0.445 | 1.6127 / 24 | asphere |
| 6 | -4.927 | 0.266 | air | asphere |
| 7 | -1.513 | 0.732 | 1.6127 / 24 | asphere |
| 8 | -0.799 | 0.032 | air | asphere |
| 9 | 1.521 | 0.455 | 1.6127 / 24 | asphere |
| 10 | 0.727 | 0.638 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.4 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.9854 | 5.1703E-02 | 2.9749E-02 | -2.6234E-01 | 8.3016E-01 | -1.326E+00 | 6.7208E-01 |
| 3 | -58.734 | 1.1583E-01 | -4.0107E-01 | 1.2453E+00 | -3.028E+00 | 2.4666E+00 | 1.0341E-01 |
| 5 | -187.33 | -2.3906E-01 | -1.6786E-01 | 1.5452E-01 | -1.8671E+00 | 3.3053E+00 | -3.6288E+00 |
| 6 | -2.306 | -1.6839E-01 | 7.6889E-02 | -4.8132E-01 | 7.6365E-01 | -6.9186E-01 | 2.5833E-01 |
| 7 | 0.37357 | 3.6741E-02 | -8.3929E-02 | -1.0778E-01 | 5.8965E-01 | -4.6881E-01 | 1.1719E-01 |
| 8 | -1.0406 | 1.8256E-01 | -2.6664E-01 | 1.3605E-01 | -5.3917E-03 | 1.0448E-02 | -7.0375E-03 |
| 9 | -13.743 | 4.5416E-02 | -2.1488E-01 | 2.1163E-01 | -1.0522E-01 | 2.5824E-02 | -2.4802E-03 |
| 10 | -4.3031 | -8.0305E-02 | 1.4138E-02 | 7.1845E-03 | -5.3835E-03 | 1.1975E-03 | -9.1525E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.52 | mm | 0.01512 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.636), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6127 in place of
  1.636. The plastics with these numbers have about such indices near 0.94 µm. The lens is written
  with these calculated indices; the index of the filter plate is the printed one.
- The table prints two numbers for the space behind the stop, 0.416 in all embodiments and 0.418 mm.
  The second one is taken: with it the focal length and the image distance come out as printed in
  all embodiments, with the first one they do not.
- The table was read by an AI from the text of the patent and traced before it was taken.
