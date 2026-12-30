# Endoscope objective, 8 elements, 0.517 mm, f/4

- lens: US12386169B2/embodiment-5
- source: US12386169B2
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.517
- f_number: 4
- half_field_deg: 117.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Hoya from a patent on objective lenses for endoscopes with more than 220
degrees of view. It has 8 elements. The focal length is 0.517 mm at f/4, with a half field of 117.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 9, diameter 0.387577.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 117.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.470595 | 0.64 | 1.883 / 40.76 | N-LASF31A, element 1, element 1 |
| 2 | 1.75 | 0.8989142 | air |  |
| 3 | 5.033335 | 0.25 | 1.95375 / 32.32 | S-LAH98, element 2, element 2 |
| 4 | 1.0292 | 0.7127569 | air |  |
| 5 | -7.05 | 1.318777 | 1.67271 / 32.25 | N-SF5, element 3, element 3 |
| 6 | -10.46952 | 0.01993368 | air |  |
| 7 | 2.44618 | 1.005609 | 1.963 / 24.11 | S-TIH57, element 4, element 4 |
| 8 | -5.766399 | 0.2006649 | air |  |
| 9 | infinity | 0.1880398 | air |  |
| 10 | 2.461588 | 0.1998451 | 1.92286 / 20.88 | N-SF66, element 5, element 5 |
| 11 | 0.9250964 | 0.6519993 | 1.59522 / 67.74 | S-FPM2, element 6, element 6 |
| 12 | -1.436212 | 0.01971113 | air |  |
| 13 | 4.717489 | 0.1996736 | 1.84666 / 23.78 | N-SF57HULTRA, element 7, element 7 |
| 14 | 0.9249851 | 0.8086821 | 1.83501 / 43.13 | N-LASF41, element 8, element 8 |
| 15 | 6.792067 | 0.325 | air |  |
| 16 | infinity | 0.4 | 1.50847 / 61.19 | cover glass |
| 17 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.517 | mm | 0.0035 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The clear diameter of the stop is printed: 0.387577 mm.
- The lens sees 235 degrees in all, so it also looks backward.
- The distances add up to 7.880 mm, table 9 prints a total length of 8.228 mm, and the focal length
  is 0.520 mm instead of 0.517 mm. One distance may be misprinted; but the picture is sharp over the
  whole field with the numbers as they are.
- The table was read by an AI from the text of the patent and traced before it was taken.
