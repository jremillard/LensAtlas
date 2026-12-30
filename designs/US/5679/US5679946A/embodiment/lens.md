# Zoom lens, 4 elements, 38 to 60 mm, f/4.4 to 7

- lens: US5679946A/embodiment
- source: US5679946A
- example: Example in text.md in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 60
- f_number: 4.4 to 7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta, from the patent "Photo-taking lens temperature
compensation system". All four lenses are plastic, so the focus moves when the camera gets warm. The
patent is about measuring the temperature and moving the lens to make up for it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 38 | 4.4 | 11.392 | 8.364718 |
| 2 | 47.8 | 5.6 | 7.102 | 19.02119 |
| 3 | 60 | 7 | 3.688 | 32.41207 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.156 | 3.4 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 11.345 | 1.42 | air | asphere |
| 3 | 22.877 | 5.55 | 1.5251 / 56.38 | element 2 |
| 4 | -12.028 | 1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | infinity | 2.75 | 1.5251 / 56.38 | element 3, asphere |
| 7 | 145.85 | 7.25 | air |  |
| 8 | -9.727 | 2.5 | 1.5251 / 56.38 | element 4 |
| 9 | -23.453 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.8294E-04 | -5.1809E-08 | 2.3184E-09 | 2.5235E-11 |
| 2 | 0 | -3.7362E-04 | 1.2697E-06 | 9.8113E-09 | 4.1149E-12 |
| 6 | 0 | 6.0112E-05 | -2.0624E-07 | 9.0545E-11 | -4.4973E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | Example in text.md in text.md |
| f_2 | focal length | position 2 | 47.8 | mm | 0.191 | printed | Example in text.md in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Example in text.md in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term A4 of surface 2 is printed +0.37362 x 10^-3. With a minus sign, like the A4 of surface 1,
  the lens is sharp at all three positions (within 0.4 mm along the axis); with the printed sign the
  edge rays miss the focus by more than 40 mm. So the minus sign was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
