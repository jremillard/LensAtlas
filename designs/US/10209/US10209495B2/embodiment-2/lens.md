# Infrared lens, 4 elements, 2.974 mm, f/2

- lens: US10209495B2/embodiment-2
- source: US10209495B2
- example: Embodiment 2, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.974
- f_number: 2
- half_field_deg: 39.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.974 mm at f/2, with a
half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.121 | air |  |
| 2 | infinity | -0.121 | air | stop |
| 3 | 1.692 | 0.484 | 1.6235 / 21.5 | asphere |
| 4 | 8.008 | 0.546 | air | asphere |
| 5 | -2.045 | 0.319 | 1.6235 / 21.5 | asphere |
| 6 | -2.148 | 0.194 | air | asphere |
| 7 | -1.172 | 0.505 | 1.6235 / 21.5 | asphere |
| 8 | -1.718 | 0.122 | air | asphere |
| 9 | 0.954 | 0.567 | 1.6235 / 21.5 | asphere |
| 10 | 1.014 | 0.744 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.365 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -6.6492 | 1.56E-01 | -1.7992E-01 | 1.114E-01 | -1.9274E-01 | 2.1906E-01 | -2.4314E-01 |
| 4 | -171.48 | -3.5026E-02 | -1.5183E-01 | 1.1305E-01 | -4.67E-01 | 6.2123E-01 | -3.0899E-01 |
| 5 | 1.5854 | -4.2226E-02 | -7.1548E-01 | 9.4217E-01 | -2.8779E-01 | 9.2263E-01 | -8.8819E-01 |
| 6 | -0.64621 | 6.3031E-01 | -1.8388E+00 | 2.1181E+00 | -1.339E+00 | 9.0509E-01 | -3.4831E-01 |
| 7 | -14.071 | 6.6874E-01 | -1.531E+00 | 1.8625E+00 | -1.9727E+00 | 1.4327E+00 | -4.3275E-01 |
| 8 | -21.856 | -1.5342E-01 | 2.832E-01 | -3.2555E-01 | 8.4369E-02 | 5.6751E-02 | -2.5133E-02 |
| 9 | -0.94836 | -3.644E-01 | 1.9139E-01 | -1.0481E-01 | 4.1103E-02 | -8.529E-03 | 6.87E-04 |
| 10 | -0.79939 | -3.2013E-01 | 1.2206E-01 | -4.2182E-02 | 8.678E-03 | -8.49E-04 | 1.1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.974 | mm | 0.01784 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.65), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6235 in place of 1.65.
  The plastics with these numbers have about such indices near 0.94 µm. The lens is written with
  these calculated indices; the index of the filter plate is the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
