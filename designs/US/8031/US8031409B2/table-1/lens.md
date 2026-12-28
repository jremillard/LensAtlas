# Telephoto lens, 14 elements, 85 mm, f/3.6

- lens: US8031409B2/table-1
- source: US8031409B2
- example: Table 1 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 3.6
- half_field_deg: 9.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Imaging lens, optical device thereof, and
method for manufacturing imaging lens". It has 14 elements with spherical surfaces only. The focal
length is 85 mm at f/3.6, with a half field of 9.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 12. The lens table prints only the whole space. The Zemax file has the
  stop 2.104 behind surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.4986 | 4.8 | 1.772499 / 49.6 | element 1 |
| 2 | -117.9415 | 0.1 | air |  |
| 3 | 44.3101 | 3 | 1.696797 / 55.53 | element 2 |
| 4 | 118.411 | 1.3 | air |  |
| 5 | -190.2091 | 1.3 | 1.717362 / 29.52 | element 3 |
| 6 | 26.8256 | 4.5 | 1.699998 / 48.08 | element 4 |
| 7 | 558.6033 | 2.49595 | air |  |
| 8 | 179.5945 | 1.3 | 1.5168 / 64.12 | element 5 |
| 9 | 21.535 | 3.2 | air |  |
| 10 | -39.8733 | 1.3 | 1.5168 / 64.12 | element 6 |
| 11 | 37.9197 | 1.8 | 1.84666 / 23.78 | element 7 |
| 12 | 122.172 | 33.57022 | air |  |
| 13 | 55.4457 | 3 | 1.5168 / 64.12 | element 8 |
| 14 | -57.4772 | 0.1 | air |  |
| 15 | 42.8755 | 1.3 | 1.755199 / 27.51 | element 9 |
| 16 | 21.4944 | 4.4 | 1.49782 / 82.56 | element 10 |
| 17 | -142.0701 | 4.99729 | air |  |
| 18 | -133.7831 | 1.3 | 1.834 / 37.16 | element 11 |
| 19 | 20.9234 | 2.8 | 1.84666 / 23.78 | element 12 |
| 20 | 44.2606 | 7.4995 | air |  |
| 21 | -23.2425 | 1.5 | 1.518229 / 58.9 | element 13 |
| 22 | -31.2679 | 0.1 | air |  |
| 23 | 88.0814 | 3.5 | 1.785896 / 44.2 | element 14 |
| 24 | -83.7255 | 41.97225 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 41.97225 | mm | 0.168 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08031409-1.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- The patent prints both parts of the space behind surface 12: 17.38925 to the stop and 16.18097
  from there. Use that place.
- The site has the same lens a second time: `US08031409-1.zmx`.
