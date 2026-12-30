# Fisheye projection lens for planetarium domes, 8 mm F/3, 180 degrees

- lens: US4070098A/claims-1-2-4
- source: US4070098A
- example: Claims 1, 2 and 4, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of 15 single glasses that throws motion pictures on the whole inside of a planetarium dome,
by the University of Arizona (Buchroeder). A relay of six lenses first makes a picture four times as
large as the film. A masking iris can stand in it. Nine more lenses throw this picture on the dome.
The relay leaves 80 mm of room between the film and the glass, which the shutter of the projector
needs. From the patent "Fisheye projection lens system for 35mm motion pictures".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 7620 from surface 1.
- Stop: 464.21 behind surface 18, as printed in the patent.
- F-number 3 (focal length divided by entrance pupil diameter).
- Half field: 90 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.8662 | 5.588 | 1.607 / 56.7 |  |
| 2 | 29.9974 | 26.3398 | air |  |
| 3 | 113.3602 | 3.81 | 1.607 / 56.7 |  |
| 4 | 29.9974 | 37.7444 | air |  |
| 5 | 147.2692 | 7.62 | 1.620 / 36.4 |  |
| 6 | -84.0232 | 26.9748 | air |  |
| 7 | -174.4726 | 3.81 | 1.620 / 36.4 |  |
| 8 | 64.4144 | 2.54 | air |  |
| 9 | 51.2572 | 12.7 | 1.607 / 56.7 |  |
| 10 | -67.0052 | 2.54 | air |  |
| 11 | 163.576 | 13.97 | 1.607 / 56.7 |  |
| 12 | -33.2486 | 2.54 | air |  |
| 13 | -28.2702 | 3.81 | 1.755 / 27.6 |  |
| 14 | -120.0912 | 61.1886 | air |  |
| 15 | infinity | 19.05 | 1.607 / 56.7 |  |
| 16 | -127.0508 | 31.8262 | air | conic, asphere |
| 17 | 127.0508 | 19.05 | 1.620 / 36.4 | picture for the iris in front of it |
| 18 | infinity | 510.2098 | air |  |
| 19 | 54.0258 | 16.383 | 1.607 / 56.7 |  |
| 20 | -907.0848 | 0.2032 | air |  |
| 21 | 48.4886 | 16.88592 | 1.607 / 56.7 |  |
| 22 | 108.9152 | 3.556 | air |  |
| 23 | -330.6572 | 3.556 | 1.755 / 27.6 |  |
| 24 | 30.7848 | 27.0764 | air |  |
| 25 | -30.7848 | 3.556 | 1.620 / 36.4 |  |
| 26 | -52.6034 | 1.778 | air |  |
| 27 | -122.1486 | 15.40764 | 1.607 / 56.7 |  |
| 28 | -50.7238 | 3.6576 | air |  |
| 29 | 145.2372 | 13.843 | 1.607 / 56.7 |  |
| 30 | -145.2372 | 80.62726 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 16 | -7.32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height | height of the picture on the film, half of its diameter | field 90 degrees | 11.5 | mm | 0.25 | printed | text: film picture of 23 mm diameter, projection angle 180 degrees |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The claims print all radii without signs, and figures 2 and 4 with the full table could not be
  read. The signs were found by trying all combinations. The first two lenses were taken as menisci
  that bulge toward the dome, as in any fisheye lens. Only one choice gives light in focus on the
  axis at F/3, a flat field to 0.15 mm out to 85 degrees, a picture of the right size and a relay
  that enlarges four times. The next best choices are blurred ten times more at the edge.
- The focal length of the table is 8.39 mm. The patent calls it nominally 8 mm.
- The table runs from the dome to the film. Light in the projector goes the other way.
- The object distance is the 25 feet to the dome that the text gives for this spacing. The patent is
  in inches. All lengths are multiplied by 25.4.
- In claims 2 and 4 the separation in a row stands before the lens of that row. The space between
  lenses IX and X is 20.087 inches, "nominal", because the lens is focused with it.
- The conic formula of the patent is an image. K = -7.32 is taken as the usual conic constant, and
  the sharp field confirms it.
- A second stop against stray light is between lenses III and IV.
- The table was read by an AI from the text of the patent and traced before it was taken.
